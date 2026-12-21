"""Tests for the quarantine function, run against a simulated AWS account (moto).

Each test builds the resources it needs, sends a GuardDuty finding shaped like
the real EventBridge event, and checks what changed in the account.
"""

import json
import os
import sys

import boto3
import pytest
from moto import mock_aws

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lambda"))
import quarantine  # noqa: E402

REGION = "us-east-1"


@pytest.fixture(autouse=True)
def aws_env(monkeypatch):
    monkeypatch.setenv("AWS_DEFAULT_REGION", REGION)
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "testing")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "testing")
    monkeypatch.setenv("DRY_RUN", "false")
    monkeypatch.setenv("MIN_ACTION_SEVERITY", "7")
    monkeypatch.delenv("ACT_ON_SAMPLES", raising=False)
    with mock_aws():
        yield


@pytest.fixture
def alerts(monkeypatch):
    """An SNS topic with an SQS queue subscribed, so tests can read alerts."""
    sns = boto3.client("sns")
    sqs = boto3.client("sqs")
    topic = sns.create_topic(Name="security-alerts")["TopicArn"]
    queue_url = sqs.create_queue(QueueName="alerts")["QueueUrl"]
    queue_arn = sqs.get_queue_attributes(QueueUrl=queue_url, AttributeNames=["QueueArn"])["Attributes"]["QueueArn"]
    sns.subscribe(TopicArn=topic, Protocol="sqs", Endpoint=queue_arn)
    monkeypatch.setenv("ALERT_TOPIC_ARN", topic)

    def read():
        msgs = sqs.receive_message(QueueUrl=queue_url, MaxNumberOfMessages=10).get("Messages", [])
        return [json.loads(m["Body"]) for m in msgs]

    return read


def make_instance():
    ec2 = boto3.client("ec2")
    ami = ec2.describe_images(Owners=["amazon"])["Images"][0]["ImageId"]
    vpc = ec2.create_vpc(CidrBlock="10.0.0.0/16")["Vpc"]["VpcId"]
    subnet = ec2.create_subnet(VpcId=vpc, CidrBlock="10.0.1.0/24")["Subnet"]["SubnetId"]
    web_sg = ec2.create_security_group(GroupName="web", Description="web", VpcId=vpc)["GroupId"]
    ec2.authorize_security_group_ingress(
        GroupId=web_sg,
        IpPermissions=[{"IpProtocol": "tcp", "FromPort": 22, "ToPort": 22, "IpRanges": [{"CidrIp": "0.0.0.0/0"}]}],
    )
    inst = ec2.run_instances(
        ImageId=ami, MinCount=1, MaxCount=1, InstanceType="t3.micro",
        SubnetId=subnet, SecurityGroupIds=[web_sg],
    )["Instances"][0]
    return inst["InstanceId"], vpc, web_sg


def ec2_finding(instance_id, ftype="CryptoCurrency:EC2/BitcoinTool.B!DNS", severity=8, sample=False):
    detail = {
        "schemaVersion": "2.0",
        "id": "finding-ec2-001",
        "type": ftype,
        "severity": severity,
        "resource": {"resourceType": "Instance", "instanceDetails": {"instanceId": instance_id}},
        "service": {"additionalInfo": {"sample": True}} if sample else {"additionalInfo": {}},
    }
    return {"source": "aws.guardduty", "detail-type": "GuardDuty Finding", "detail": detail}


def key_finding(user, key_id, user_type="IAMUser", severity=8):
    detail = {
        "id": "finding-key-001",
        "type": "UnauthorizedAccess:IAMUser/MaliciousIPCaller.Custom",
        "severity": severity,
        "resource": {
            "resourceType": "AccessKey",
            "accessKeyDetails": {"accessKeyId": key_id, "userName": user, "userType": user_type},
        },
        "service": {"additionalInfo": {}},
    }
    return {"source": "aws.guardduty", "detail-type": "GuardDuty Finding", "detail": detail}


def eni_groups(inst):
    """Security groups stored on the instance's network interfaces.

    moto's describe calls always add the instance's launch-time groups to each
    interface, which real AWS does not do. Reading moto's stored value shows
    what the modify call actually set, which is what AWS would report.
    """
    from moto.core import DEFAULT_ACCOUNT_ID
    from moto.ec2.models import ec2_backends

    backend = ec2_backends[DEFAULT_ACCOUNT_ID][REGION]
    return {
        g.id
        for eni in inst["NetworkInterfaces"]
        for g in backend.get_network_interface(eni["NetworkInterfaceId"])._group_set
    }


def instance_state(instance_id):
    ec2 = boto3.client("ec2")
    inst = ec2.describe_instances(InstanceIds=[instance_id])["Reservations"][0]["Instances"][0]
    tags = {t["Key"]: t["Value"] for t in inst.get("Tags", [])}
    sgs = eni_groups(inst)
    protected = ec2.describe_instance_attribute(InstanceId=instance_id, Attribute="disableApiTermination")
    snaps = ec2.describe_snapshots(
        OwnerIds=["self"], Filters=[{"Name": "tag:quarantine:source-instance", "Values": [instance_id]}]
    )["Snapshots"]
    return tags, sgs, protected["DisableApiTermination"]["Value"], snaps, inst["State"]["Name"]


def test_high_severity_instance_is_isolated_not_stopped(alerts):
    instance_id, vpc, web_sg = make_instance()
    result = quarantine.handler(ec2_finding(instance_id))

    tags, sgs, protected, snaps, state = instance_state(instance_id)
    ec2 = boto3.client("ec2")
    iso = ec2.describe_security_groups(
        Filters=[{"Name": "group-name", "Values": ["quarantine-isolation"]}, {"Name": "vpc-id", "Values": [vpc]}]
    )["SecurityGroups"][0]

    assert sgs == {iso["GroupId"]}
    assert iso["IpPermissions"] == [] and iso["IpPermissionsEgress"] == []
    assert protected is True
    assert len(snaps) == 1
    assert state == "running"
    assert tags["quarantine:status"] == "isolated"
    assert tags["quarantine:original-sgs"] == web_sg
    assert result["decision"].startswith("contain EC2 instance")
    assert len(alerts()) == 1


def test_second_event_changes_nothing(alerts):
    instance_id, _, _ = make_instance()
    quarantine.handler(ec2_finding(instance_id))
    result = quarantine.handler(ec2_finding(instance_id))

    _, _, _, snaps, _ = instance_state(instance_id)
    assert result["actions"] == ["already isolated, no change"]
    assert len(snaps) == 1


def test_isolation_group_is_reused_in_same_vpc():
    ec2 = boto3.client("ec2")
    first, vpc, sg = make_instance()
    subnet = ec2.describe_subnets(Filters=[{"Name": "vpc-id", "Values": [vpc]}])["Subnets"][0]["SubnetId"]
    ami = ec2.describe_images(Owners=["amazon"])["Images"][0]["ImageId"]
    second = ec2.run_instances(
        ImageId=ami, MinCount=1, MaxCount=1, SubnetId=subnet, SecurityGroupIds=[sg]
    )["Instances"][0]["InstanceId"]

    quarantine.handler(ec2_finding(first))
    quarantine.handler(ec2_finding(second))

    groups = ec2.describe_security_groups(Filters=[{"Name": "group-name", "Values": ["quarantine-isolation"]}])
    assert len(groups["SecurityGroups"]) == 1


def test_dry_run_reports_but_changes_nothing(monkeypatch, alerts):
    monkeypatch.setenv("DRY_RUN", "true")
    instance_id, _, web_sg = make_instance()
    result = quarantine.handler(ec2_finding(instance_id))

    tags, sgs, protected, snaps, _ = instance_state(instance_id)
    assert sgs == {web_sg}
    assert protected is False
    assert snaps == []
    assert "quarantine:status" not in tags
    assert any(a.startswith("would move") for a in result["actions"])
    assert alerts()[0]["Subject"].startswith("[DRY RUN]")


def test_below_threshold_only_alerts(alerts):
    instance_id, _, web_sg = make_instance()
    result = quarantine.handler(ec2_finding(instance_id, severity=5))

    _, sgs, _, _, _ = instance_state(instance_id)
    assert sgs == {web_sg}
    assert result["actions"] == []
    assert "below" in result["decision"]
    assert len(alerts()) == 1


def test_sample_findings_do_not_trigger_action():
    instance_id, _, web_sg = make_instance()
    result = quarantine.handler(ec2_finding(instance_id, sample=True))

    _, sgs, _, _, _ = instance_state(instance_id)
    assert sgs == {web_sg}
    assert "sample" in result["decision"]


def test_unlisted_finding_type_only_alerts():
    instance_id, _, web_sg = make_instance()
    result = quarantine.handler(ec2_finding(instance_id, ftype="Recon:EC2/PortProbeUnprotectedPort"))

    _, sgs, _, _, _ = instance_state(instance_id)
    assert sgs == {web_sg}
    assert "no automatic action" in result["decision"]


def test_compromised_user_key_is_deactivated_not_deleted(alerts):
    iam = boto3.client("iam")
    iam.create_user(UserName="ci-deploy")
    key_id = iam.create_access_key(UserName="ci-deploy")["AccessKey"]["AccessKeyId"]

    quarantine.handler(key_finding("ci-deploy", key_id))

    keys = iam.list_access_keys(UserName="ci-deploy")["AccessKeyMetadata"]
    tags = {t["Key"]: t["Value"] for t in iam.list_user_tags(UserName="ci-deploy")["Tags"]}
    assert len(keys) == 1
    assert keys[0]["Status"] == "Inactive"
    assert tags["quarantine:deactivated-key"] == key_id


def test_role_credentials_are_left_for_a_person():
    iam = boto3.client("iam")
    iam.create_user(UserName="someone")
    result = quarantine.handler(key_finding("app-role", "ASIAEXAMPLE", user_type="AssumedRole"))

    assert result["actions"] == []
    assert "by hand" in result["decision"]
