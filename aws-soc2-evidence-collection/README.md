# AWS SOC 2 Evidence Collection

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

How to use AWS CloudTrail and AWS Config to automatically collect
SOC 2 audit evidence, continuously, accurately, and in a format
your auditor will accept.

---

## What this covers

Collecting evidence by hand before every audit takes weeks. If your
infrastructure runs on AWS, two native services remove most of that
work: CloudTrail and AWS Config.

This guide walks through exactly how to set them up, what to look
for, and how to export evidence for your auditor. For a worked example
with console screenshots, see the
[continuous compliance case study](../aws-continuous-compliance/case-study.md).

---

## The two services

| Service | What it does | SOC 2 value |
|---------|-------------|-------------|
| AWS CloudTrail | Records every API call and user action | Login history, MFA evidence, permission changes |
| AWS Config | Continuously evaluates resource configurations | Compliance history across the full audit period |

---

## SOC 2 controls covered

| AWS Config Rule | What it checks | SOC 2 control |
|----------------|---------------|---------------|
| `mfa-enabled-for-iam-console-access` | MFA on all IAM users | CC6.1 |
| `root-account-mfa-enabled` | MFA on root account | CC6.1 |
| `cloudtrail-enabled` | CloudTrail active in all regions | CC7.2 |
| `s3-bucket-public-read-prohibited` | No public S3 buckets | CC6.1, CC6.6 |
| `encrypted-volumes` | EBS volumes encrypted at rest | CC6.1 |
| `iam-password-policy` | Password complexity enforced | CC6.1 |
| `vpc-flow-logs-enabled` | VPC flow logs active | CC7.2 |
| `access-keys-rotated` | IAM keys rotated within 90 days | CC6.1 |

---

## CloudTrail: key events to capture

| Event name | What it shows | SOC 2 control |
|-----------|--------------|---------------|
| `ConsoleLogin` | Who logged in and whether MFA was used | CC6.1 |
| `CreateUser` / `DeleteUser` | IAM user lifecycle | CC6.2 |
| `AttachUserPolicy` | Permission changes | CC6.3 |
| `PutBucketPolicy` | S3 access changes | CC6.1, CC6.3 |
| `StopLogging` | CloudTrail tampering attempts | CC7.2 |

---

## Setup checklist

- [ ] Create a CloudTrail trail, multi-region, logging to S3
- [ ] Enable AWS Config with continuous recording
- [ ] Add all SOC 2 Config rules listed above
- [ ] Fix any noncompliant findings before audit fieldwork
- [ ] Export CloudTrail ConsoleLogin events for full audit period
- [ ] Export Config compliance history for full audit period

Start the trail before the audit period starts. CloudTrail's event history
keeps only 90 days. Older events exist only if a trail was already writing
them to S3, and an auditor testing a 12-month Type II period will ask for
all twelve months.

---

## Related resources

**[SOC 2 Audit Prep](../soc2-audit-prep/)**
Excel workbook: evidence tracker, gap assessment, control
testing log, PBC tracker, and audit checklist.

---

## Disclaimer

Examples are based on a demo AWS environment and adapted for educational use.


---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
