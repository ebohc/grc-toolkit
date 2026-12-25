# AWS Account Baseline and Automatic Threat Response

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

A new AWS account fails most of its own security benchmark on day one. This project fixes that with one Terraform deployment, then answers the question most cloud security programs skip: **when GuardDuty finds something at 2 a.m., what happens next?**

Here, the answer is automatic containment. A compromised server gets cut off from the network, and a stolen access key gets switched off within minutes of the finding, with the evidence kept and a person told.

> **Status: built and tested, not deployed.** The code has not been run in a live AWS account. Instead, the response function passes 9 tests against a simulated AWS account, the Terraform passes 6 plan tests against a mocked AWS provider, and a security scanner passes 141 checks with 0 failures. The results are below, and every test is in this folder so you can rerun them.

## What gets deployed

```mermaid
flowchart LR
    GD[GuardDuty finding] --> EB[EventBridge rule<br/>severity 4 and up]
    EB --> L[Quarantine function]
    L -->|severity 7+, known type| C{Resource}
    C -->|EC2 instance| I[Isolate network<br/>snapshot disks<br/>block termination]
    C -->|IAM user key| K[Deactivate key<br/>tag user]
    L --> SNS[Email alert<br/>every finding]
    L -.->|fails after retries| SNS
```

| Layer | What it does | Security Hub CSPM control it closes |
|---|---|---|
| CloudTrail | Logs every API call in every region, with tamper detection, encrypted, sent to CloudWatch for alarms | CloudTrail.1, .2, .4 |
| Root alarm | Emails you, usually within 15 minutes, whenever the root user is used | CIS monitoring guidance |
| AWS Config | Records every resource change. Security Hub CSPM needs it to score most controls | Config.1 |
| GuardDuty | Detects threats from CloudTrail, VPC flow, and DNS logs | GuardDuty.1 |
| Security Hub CSPM | Scores the account against CIS AWS Foundations v5.0.0 and AWS Foundational Security Best Practices | |
| Account guardrails | S3 public access blocked account-wide, EBS encrypted by default, password policy, external access analyzer, security contact | S3.1, EC2.7, IAM.7, IAM.28, Account.1 |
| Budget alarm | Emails at 80% of a monthly limit. Stolen keys are most often used for crypto mining, and the bill shows it first | |
| Quarantine function | Contains compromised instances and keys automatically | |

**A note on names.** In 2025 AWS renamed the original Security Hub to Security Hub CSPM and gave the Security Hub name to a newer service that correlates findings across GuardDuty, Inspector, and CSPM. This project deploys CSPM, which the newer service needs switched on anyway. It uses CIS v5.0.0, the newest CIS version CSPM supports. That version drops the old requirement to send CloudTrail to CloudWatch Logs. The trail still does, because the root alarm depends on it.

## How the response works

GuardDuty rates findings from 1 to 10. The function sorts each one into a decision:

| Finding | Decision | Why |
|---|---|---|
| Severity below 7 | Email only | Medium findings are often noise. A person decides. |
| GuardDuty sample finding | Email only | Samples point at fake resources. Acting on them proves nothing and can break things. |
| High severity, EC2 type such as `CryptoCurrency:EC2/BitcoinTool.B!DNS` or `Backdoor:EC2/C&CActivity.B` | Isolate the instance | A compromised server talking out is the expensive case. |
| High severity, IAM user key such as `UnauthorizedAccess:IAMUser/MaliciousIPCaller` | Deactivate the key | Stops further use of the stolen key immediately. |
| Credentials from a role, not a user | Email only, with instructions | Role sessions cannot be switched off one key at a time. A person revokes them. |
| Any other type | Email only | No automatic action without a tested playbook. |

**Isolating an instance means:**
1. Tag it first, so a failure part way through still leaves a record.
2. Move every network interface into a security group with no inbound and no outbound rules.
3. Turn on termination protection, so nobody deletes the evidence by accident.
4. Snapshot every disk for forensics.
5. Record the original security groups in a tag, so the instance can be restored.

It does **not** stop or terminate the instance. Stopping clears memory, which is often where the attacker's tools live.

## Judgment calls

**Start in dry run.** The function deploys with `dry_run = true`. For the first two weeks it emails what it would have done and changes nothing. Automatic containment that fires on a false positive takes down production, and the team stops trusting it. Two weeks of dry-run alerts show you the false positive rate before anything is cut off.

**Contain, never destroy.** Keys are deactivated, not deleted. Instances are isolated, not terminated. Every action can be reversed in a minute if the finding was wrong. A deleted key or a terminated instance cannot be.

**Act on a short list.** The function acts only on finding types where isolation is the right first move. Reconnaissance findings, such as a port probe, mean someone is knocking, not that they got in. Isolating on those would cause more outages than attacks stop.

**Failures still reach a person.** If the function crashes, Lambda retries it twice, then sends the event to the same alert email. If EventBridge cannot reach the function at all, it retries 4 times over up to an hour. A finding is not silently lost.

**Expiring passwords is left off on purpose.** The scanner flags the password policy for not forcing a change every 90 days. NIST SP 800-63B advises against forced rotation because it pushes people to predictable passwords. The real fix is no IAM users at all, with people signing in through IAM Identity Center.

## Evidence

### The response function, tested against a simulated AWS account

[moto](https://github.com/getmoto/moto) simulates EC2, IAM, and SNS. Each test builds real resources in the simulation, sends a GuardDuty finding shaped like the real event, and checks what changed.

![9 response function tests passing](screenshots/01-response-function-tests.png)

The tests prove the instance keeps running, the isolation group has zero rules in either direction, a second alert for the same instance takes no new snapshot, dry run changes nothing, and a stolen key ends up inactive but not deleted.

### The Terraform, planned against a mocked AWS provider

`terraform test` plans the full deployment with a fake AWS provider and checks the settings an auditor asks about. To confirm the tests can fail, I switched off CloudTrail log validation. The test caught it.

![6 Terraform plan tests passing](screenshots/02-terraform-plan-tests.png)

### Security scan of the Terraform

[Checkov](https://www.checkov.io/) runs 152 policy checks against the code. 141 pass. The other 11 are suppressed in the code, each with a written reason next to the resource. A suppression without a reason is a finding. A suppression with one is a risk decision.

![Checkov: 141 passed, 0 failed, 11 skipped](screenshots/03-checkov-scan.png)

## What a reviewer would flag

1. **Not deployed.** Simulations prove the logic. They do not prove AWS permissions, timing, or service limits. A live test would use a disposable instance and GuardDuty's documented test domains to trigger a real finding.
2. **Isolation does not cut connections already open.** Changing a security group stops new connections. AWS keeps existing tracked connections alive. A full playbook also applies a deny-all network ACL to the subnet, which affects every instance in it. That is why it is a person's call, not automatic.
3. **Auto Scaling can undo containment.** If the instance belongs to an Auto Scaling group, the group can mark it unhealthy and replace it, which terminates the evidence. The function should detach the instance from the group first. Not built yet.
4. **The simulator has gaps.** moto reports an instance's original security groups alongside new ones after a change, which real AWS does not. The tests read the stored value to work around it, and the workaround is commented in the code.
5. **One region, one account.** GuardDuty and Security Hub CSPM are regional. A company needs this in every region it uses, managed from a delegated admin account through AWS Organizations.
6. **No log bucket access logs or cross-region copy.** Both are accepted gaps for one account, written into the scan exceptions. A regulated company would add both.
7. **Root account steps are manual.** Hardware MFA on root (IAM.6), no root access keys (IAM.4), and moving people to IAM Identity Center cannot be done in Terraform. They are listed in the deploy steps below.

## Framework mapping

| Control | ISO 27001:2022 | NIST CSF 2.0 | CIS Controls v8.1 | SOC 2 |
|---|---|---|---|---|
| CloudTrail in every region with validation | 8.15 Logging | DE.CM-09, PR.PS-04 | 8.2 Collect audit logs | CC7.2 |
| GuardDuty and Security Hub CSPM | 8.16 Monitoring activities | DE.CM-01, DE.AE-02 | 13.1 Centralize security event alerting | CC7.2 |
| Automatic containment | 5.26 Response to information security incidents | RS.MI-01 | 17.4 Establish an incident response process | CC7.4 |
| Forensic snapshots and tags | 5.28 Collection of evidence | RS.AN-03 | 17.4 Establish an incident response process | CC7.4 |
| Account guardrails | 8.9 Configuration management | PR.PS-01 | 4.1 Secure configuration process | CC6.1, CC6.6 |
| Encryption by default | 8.24 Use of cryptography | PR.DS-01 | 3.11 Encrypt sensitive data at rest | CC6.1 |
| Budget alarm | 8.16 Monitoring activities | DE.CM-09 | No direct safeguard | CC7.2 |
| Scanner exceptions with reasons | 5.36 Compliance with policies and standards | GV.RM-04 | 16.1 Secure application development process | CC3.2 |

## Deploy it

```bash
cd terraform
cp terraform.tfvars.example terraform.tfvars   # set your email and security contact
terraform init
terraform plan
terraform apply
```

Then, by hand:
1. Confirm the SNS email subscription AWS sends you.
2. Put hardware or passkey MFA on the root user and delete any root access keys.
3. Create your daily sign-in in IAM Identity Center. Stop using root.
4. In GuardDuty, generate sample findings. You get emails marked as samples, and nothing is changed.
5. After two weeks of reviewing dry-run emails, set `dry_run = false` and apply.

**Cost estimate, not measured:** GuardDuty and Security Hub CSPM each start with a 30-day free trial. The first CloudTrail copy of management events is free. After the trials, a quiet single account runs a few dollars a month, mostly Config, the KMS key, and GuardDuty. The budget alarm defaults to $10.

## Run the tests yourself

```bash
pip install 'moto[ec2,iam,sns,sqs]' boto3 pytest checkov
pytest -v tests                      # response function, 9 tests
cd terraform && terraform init -backend=false && terraform test   # 6 plan tests
checkov -d .                         # security scan
```

## Files

| Path | What it is |
|---|---|
| [lambda/quarantine.py](lambda/quarantine.py) | The response function |
| [tests/test_quarantine.py](tests/test_quarantine.py) | 9 tests against simulated AWS |
| [terraform/](terraform) | The baseline: logging, detection, hardening, response |
| [terraform/tests/baseline.tftest.hcl](terraform/tests/baseline.tftest.hcl) | 6 plan tests against a mocked provider |
| [evidence/](evidence) | Raw output of every test and scan |

## Related

- [Continuous Compliance with GuardDuty and Config](../aws-continuous-compliance): turning findings into compliance evidence
- [Identity and Access Governance](../identity-access-governance): leaver, mover and admin access controls
- [Incident Response Runbook](../incident-response-runbook): what the people do after the function acts

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
