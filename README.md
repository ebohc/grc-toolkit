# GRC Toolkit

How I build, run, and report on a security compliance program. Each folder answers a question a CISO, an auditor, or a board member will ask.

Company examples use a fictional business called Meridian Retail Co. unless the page says otherwise. No client or employer data appears in this repository.

## If you have twenty minutes

1. [Executive Risk Reporting](./executive-risk-reporting): a board report with eight risk indicators, a stated risk appetite, and three decisions for leadership to make.
2. [AI Governance Program](./ai-governance-program): an AI inventory, risk tiering, and 18 controls mapped to ISO/IEC 42001, the NIST AI RMF, and the EU AI Act.
3. [Zero-to-Audit-Ready Runbook](./audit-readiness-runbook): eight phases for taking a company from no program to its first SOC 2 Type II or ISO 27001 audit.
4. [GRC Team Operating Model](./grc-team-operating-model): responsibilities, a 12-month calendar, a capacity model, a career ladder, and an interview scorecard for a GRC team.
5. [AWS Continuous Compliance case study](./aws-continuous-compliance/case-study.md): a control gap found in a live AWS account, fixed, and re-tested.

## What leadership asks

| Question | Where I answer it |
|---|---|
| Are we inside our risk appetite, and what do you need from us? | [Executive Risk Reporting](./executive-risk-reporting) |
| If ransomware hit tonight, what comes back first, and have we proven it? | [Ransomware Resilience and Recovery](./ransomware-resilience) |
| How is the GRC team run, and do we need more people? | [GRC Team Operating Model](./grc-team-operating-model) |
| Which GRC platform should we buy? | [GRC Platform Selection](./grc-platform-selection) |
| How long until we pass an audit, and in what order do we work? | [Audit Readiness Runbook](./audit-readiness-runbook) |
| What AI are we using, and which of it could hurt us? | [AI Governance Program](./ai-governance-program) |
| Can one control satisfy three frameworks? | [SOC 2, ISO 27001, and PCI DSS Crosswalk](./crosswalk) |
| What happens if a critical vendor goes down for three weeks? | [Vendor Risk Framework](./vendor-risk-assessment-framework) and the [Change Healthcare analysis](./incident-response-runbook) |

## What auditors ask

| Question | Where I answer it |
|---|---|
| Where is your evidence, and who owns each control? | [SOC 2 Audit Prep](./soc2-audit-prep) |
| How did you test that control, and how sure are you? | [Control Testing Method](./control-testing-method) |
| Who has access, and does it go away when they leave? | [Identity and Access Governance](./identity-access-governance) |
| Why did you choose that frequency? | [PCI DSS Targeted Risk Analysis](./pci-dss-tra), with all nine frequency-based TRAs worked through |
| Why should I accept a control you designed yourself? | [PCI DSS Customized Approach Playbook](./pci-customized-approach) |
| Can you show the control ran all year? | [AWS SOC 2 Evidence Collection](./aws-soc2-evidence-collection) |
| Do we report this breach, and to whom? | [Canadian Privacy Program](./canadian-privacy-program), under PIPEDA and Quebec Law 25 |
| Which policy covers this requirement? | [Policy Library and Mapping](./security-policies-main), based on CIS and MS-ISAC templates |

## What engineering and security teams ask

| Question | Where I answer it |
|---|---|
| Which findings do we fix first, and by when? | [Vulnerability Management Program](./vulnerability-management-program) |
| How do we stop sensitive data leaving without blocking normal work? | [Data Classification and Loss Prevention](./data-classification-dlp) |
| The scan came back clean. Are we safe? | [Scan Coverage Reference](./vulnerability-scan-coverage) |
| Who outside the company can reach our data? | [IAM Access Analyzer](./iam-access-analyzer), with a live case study |
| How do we catch drift between audits? | [AWS Continuous Compliance](./aws-continuous-compliance), with Terraform |
| Where do security checks belong in the pipeline? | [SDLC Risk Governance](./sdlc-risk-governance), with runnable scan scripts |
| What do we do in the first hour of an incident? | [Incident Response Runbook](./incident-response-runbook) and [Plan Templates](./incident-response-plan-main) |

## Regulatory references

- [EU Regulatory Template](./eu-regulatory-compliance-template): DORA, NIS2, EU AI Act, and CSRD, with analyst and auditor views
- [CPCSC Template](./cpcsc-compliance-template): Canada's defence supplier certification, compared with US CMMC
- [Security Frameworks Master Template](./security-frameworks-master-template): nine frameworks side by side

## How I work

**Evidence comes first.** I define the proof when I design the control. A control that leaves no record will fail a Type II audit even if the team runs it every week.

**Build once, to the strictest requirement.** PCI DSS usually sets the bar for logging and key management. Meeting it there covers SOC 2 and ISO 27001.

**Every risk gets an owner and a date.** A register without both is a list.

**I say what I have not tested.** Case studies marked live ran in a real AWS account. The Terraform has not been applied to a live account, and its page says so.

## Use and corrections

Framework references were checked in December 2026. Standards change, so confirm against the current text before you rely on a mapping. If you find an error, open an issue.

My own work here is under the [MIT License](./LICENSE). The policy templates keep their original authors' terms.

---

Victor Eboh, Team Lead, Security Analyst (GRC) | CISM, CRISC, CySA+, ISO 27001 Lead Implementer

[GitHub](https://github.com/ebohc) | ebohc@protonmail.com
