"""Contain a compromised EC2 instance or IAM access key when GuardDuty raises a finding.

Triggered by an EventBridge rule on GuardDuty findings. Design rules:

* Contain, never destroy. Instances are isolated and snapshotted, not stopped or
  terminated, so memory and disk evidence survive. Access keys are deactivated,
  not deleted, so they can be restored if the finding is a false positive.
* Act only on high severity findings of known types. Everything else is sent to
  the alert topic for a person to decide.
* Safe to run twice. A second event for the same resource changes nothing.
* DRY_RUN=true reports what would happen without changing anything.
"""

import json
import logging
import os
from datetime import datetime, timezone

import boto3

LOG = logging.getLogger()
LOG.setLevel(logging.INFO)

ISOLATION_SG_NAME = "quarantine-isolation"
QUARANTINE_TAG = "quarantine:status"

# GuardDuty finding type prefixes this function will act on.
EC2_ACTION_PREFIXES = (
    "Backdoor:EC2/",
    "CryptoCurrency:EC2/",
    "Trojan:EC2/",
    "UnauthorizedAccess:EC2/",
    "Impact:EC2/",
)
KEY_ACTION_PREFIXES = (
    "UnauthorizedAccess:IAMUser/",
    "CredentialAccess:IAMUser/",
    "Exfiltration:IAMUser/",
    "Impact:IAMUser/",
    "Persistence:IAMUser/",
    "PrivilegeEscalation:IAMUser/",
    "Stealth:IAMUser/",
)


def _env_bool(name, default):
    return os.environ.get(name, str(default)).strip().lower() == "true"


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def handler(event, context=None):
    dry_run = _env_bool("DRY_RUN", True)
    act_on_samples = _env_bool("ACT_ON_SAMPLES", False)
    min_severity = float(os.environ.get("MIN_ACTION_SEVERITY", "7"))
    topic_arn = os.environ.get("ALERT_TOPIC_ARN")

    detail = event.get("detail", {})
    finding_id = detail.get("id", "unknown")
    finding_type = detail.get("type", "unknown")
    severity = float(detail.get("severity", 0))
    resource = detail.get("resource", {})
    is_sample = bool(detail.get("service", {}).get("additionalInfo", {}).get("sample"))

    result = {
        "finding_id": finding_id,
        "finding_type": finding_type,
        "severity": severity,
        "dry_run": dry_run,
        "decision": None,
        "actions": [],
    }

    if severity < min_severity:
        result["decision"] = f"notify only: severity {severity} is below {min_severity}"
    elif is_sample and not act_on_samples:
        result["decision"] = "notify only: GuardDuty sample finding"
    elif resource.get("resourceType") == "Instance" and finding_type.startswith(EC2_ACTION_PREFIXES):
        instance_id = resource.get("instanceDetails", {}).get("instanceId")
        result["decision"] = f"contain EC2 instance {instance_id}"
        result["actions"] = isolate_instance(instance_id, finding_id, dry_run)
    elif resource.get("resourceType") == "AccessKey" and finding_type.startswith(KEY_ACTION_PREFIXES):
        key = resource.get("accessKeyDetails", {})
        if key.get("userType") != "IAMUser":
            result["decision"] = (
                f"notify only: credentials belong to a {key.get('userType')}, not an IAM user. "
                "Revoke the role's active sessions by hand."
            )
        else:
            result["decision"] = f"deactivate access key for {key.get('userName')}"
            result["actions"] = deactivate_key(key.get("userName"), key.get("accessKeyId"), finding_id, dry_run)
    else:
        result["decision"] = "notify only: no automatic action for this finding type"

    LOG.info(json.dumps(result))
    notify(topic_arn, result)
    return result


def isolate_instance(instance_id, finding_id, dry_run):
    ec2 = boto3.client("ec2")
    reservations = ec2.describe_instances(InstanceIds=[instance_id])["Reservations"]
    instance = reservations[0]["Instances"][0]
    tags = {t["Key"]: t["Value"] for t in instance.get("Tags", [])}

    if tags.get(QUARANTINE_TAG) == "isolated":
        return ["already isolated, no change"]

    planned = []
    vpc_id = instance["VpcId"]
    enis = instance.get("NetworkInterfaces", [])
    volumes = [m["Ebs"]["VolumeId"] for m in instance.get("BlockDeviceMappings", []) if "Ebs" in m]
    original_sgs = sorted({g["GroupId"] for eni in enis for g in eni.get("Groups", [])})

    if dry_run:
        planned.append(f"would move {len(enis)} network interface(s) to {ISOLATION_SG_NAME} in {vpc_id}")
        planned.append("would turn on termination protection")
        planned.extend(f"would snapshot {v}" for v in volumes)
        planned.append(f"would tag instance {QUARANTINE_TAG}=isolated")
        return planned

    sg_id = _isolation_group(ec2, vpc_id)

    # Tag first so a failure part way through still leaves a record.
    ec2.create_tags(
        Resources=[instance_id],
        Tags=[
            {"Key": QUARANTINE_TAG, "Value": "isolating"},
            {"Key": "quarantine:finding-id", "Value": finding_id[:255]},
            {"Key": "quarantine:original-sgs", "Value": ",".join(original_sgs)[:255]},
            {"Key": "quarantine:time", "Value": _now()},
        ],
    )

    for eni in enis:
        ec2.modify_network_interface_attribute(NetworkInterfaceId=eni["NetworkInterfaceId"], Groups=[sg_id])
        planned.append(f"moved {eni['NetworkInterfaceId']} to {sg_id}")

    ec2.modify_instance_attribute(InstanceId=instance_id, DisableApiTermination={"Value": True})
    planned.append("turned on termination protection")

    for vol in volumes:
        snap = ec2.create_snapshot(
            VolumeId=vol,
            Description=f"Forensic copy for GuardDuty finding {finding_id}"[:255],
            TagSpecifications=[{
                "ResourceType": "snapshot",
                "Tags": [
                    {"Key": "quarantine:finding-id", "Value": finding_id[:255]},
                    {"Key": "quarantine:source-instance", "Value": instance_id},
                ],
            }],
        )
        planned.append(f"snapshot {snap['SnapshotId']} of {vol}")

    ec2.create_tags(Resources=[instance_id], Tags=[{"Key": QUARANTINE_TAG, "Value": "isolated"}])
    planned.append(f"tagged {QUARANTINE_TAG}=isolated")
    return planned


def _isolation_group(ec2, vpc_id):
    """Return a security group in the VPC with no inbound and no outbound rules."""
    found = ec2.describe_security_groups(
        Filters=[
            {"Name": "vpc-id", "Values": [vpc_id]},
            {"Name": "group-name", "Values": [ISOLATION_SG_NAME]},
        ]
    )["SecurityGroups"]
    if found:
        group = found[0]
    else:
        sg_id = ec2.create_security_group(
            GroupName=ISOLATION_SG_NAME,
            Description="No inbound or outbound traffic. Used to contain compromised instances.",
            VpcId=vpc_id,
        )["GroupId"]
        group = ec2.describe_security_groups(GroupIds=[sg_id])["SecurityGroups"][0]

    # New groups allow all outbound traffic by default. Remove every rule.
    if group.get("IpPermissionsEgress"):
        ec2.revoke_security_group_egress(GroupId=group["GroupId"], IpPermissions=group["IpPermissionsEgress"])
    if group.get("IpPermissions"):
        ec2.revoke_security_group_ingress(GroupId=group["GroupId"], IpPermissions=group["IpPermissions"])
    return group["GroupId"]


def deactivate_key(user_name, access_key_id, finding_id, dry_run):
    iam = boto3.client("iam")
    keys = iam.list_access_keys(UserName=user_name)["AccessKeyMetadata"]
    match = [k for k in keys if k["AccessKeyId"] == access_key_id]
    if not match:
        return [f"key {access_key_id} not found on {user_name}, no change"]
    if match[0]["Status"] == "Inactive":
        return ["already inactive, no change"]
    if dry_run:
        return [f"would deactivate {access_key_id} on {user_name}", f"would tag {user_name}"]

    iam.update_access_key(UserName=user_name, AccessKeyId=access_key_id, Status="Inactive")
    iam.tag_user(
        UserName=user_name,
        Tags=[
            {"Key": "quarantine:finding-id", "Value": finding_id[:255]},
            {"Key": "quarantine:deactivated-key", "Value": access_key_id},
            {"Key": "quarantine:time", "Value": _now()},
        ],
    )
    return [f"deactivated {access_key_id} on {user_name}", f"tagged {user_name}"]


def notify(topic_arn, result):
    if not topic_arn:
        return
    prefix = "[DRY RUN] " if result["dry_run"] else ""
    subject = f"{prefix}GuardDuty {result['severity']:.0f}: {result['finding_type']}"[:100]
    boto3.client("sns").publish(TopicArn=topic_arn, Subject=subject, Message=json.dumps(result, indent=2))
