# GRC Toolkit

How I build, run, and report on a security compliance program. Each folder answers a question a CISO, an auditor, or a board member will ask.

Company examples use a fictional business called Meridian Retail Co. unless the page says otherwise. No client or employer data appears in this repository.

**Try it live:** [GRC Workbench](https://eboh.ca/grc-workbench/) runs ISO 27001, NIST CSF 2.0 and CPCSC Level 1 for a made-up manufacturer, in your browser. Change an answer and watch the board summary update. Nothing to install, no login.

## Start here

| Project | Question it answers |
|---|---|
| [Executive Risk Reporting](./executive-risk-reporting) | Are we inside our risk appetite, and what does leadership need to decide? |
| [AI Governance Program](./ai-governance-program) | What AI are we using, and which of it could hurt us? |
| [SOX IT General Controls Program](./sox-itgc-program) | How do year-one audit gaps close before the auditor tests them? |
| [GRC Team Operating Model](./grc-team-operating-model) | How is the GRC team run, and does it need more people? |
| [Zero-to-Audit-Ready Runbook](./audit-readiness-runbook) | In what order do we work to pass a first SOC 2 Type II or ISO 27001 audit? |
| [Ransomware Resilience and Recovery](./ransomware-resilience) | If ransomware hit tonight, what comes back first, and have we proven it? |
| [Control Testing Method](./control-testing-method) | Did the control work all year, and how sure are we? |
| [Identity and Access Governance](./identity-access-governance) | Who has access, and does it go away when they leave? |
| [Canadian Privacy Program](./canadian-privacy-program) | Do we report this breach under PIPEDA or Quebec Law 25, and to whom? |
| [AWS Continuous Compliance case study](./aws-continuous-compliance/case-study.md) | Can you show a real gap found, fixed, and re-tested? |
| [Domain and Email Security case study](./domain-email-security-case-study) | Can anyone send email as us, or take over our domain? Live on eboh.ca, with screenshots and commands to check |
| [Zero Trust Lab case study](./zero-trust-lab) | Can a private app stay private without a VPN? Live login protection and DNS filtering, with the failures shown |
| [AWS Baseline and Automatic Threat Response](./aws-baseline-auto-response) | When GuardDuty fires at 2 a.m., what happens before anyone wakes up? Terraform plus a tested containment function |

## Everything else, by area

**Leadership and planning**
- [Security Budget and Business Case](./security-budget-business-case): run and change budget, a business case with its weak point stated, and requests ranked by loss removed
- [GRC Platform Selection](./grc-platform-selection): knockouts, a locked scorecard, a scripted demo, and three-year cost
- [Security Due Diligence for Acquisitions](./acquisition-security-due-diligence): pre-signing questions, a target risk score, and a day 1 to 100 plan

**Audit and assurance**
- [SOC 2 Audit Prep](./soc2-audit-prep): evidence tracker, control testing log, and readiness dashboard
- [AWS SOC 2 Evidence Collection](./aws-soc2-evidence-collection): CloudTrail and Config evidence mapped to SOC 2 criteria
- [PCI DSS Targeted Risk Analysis](./pci-dss-tra): all nine frequency-based TRAs worked through
- [PCI DSS Customized Approach Playbook](./pci-customized-approach): when to use it and how to get a QSA to accept it
- [SOC 2, ISO 27001, and PCI DSS Crosswalk](./crosswalk): where one control covers three frameworks, and where it does not
- [Policy Library and Mapping](./security-policies-main): 28 policies based on CIS and MS-ISAC templates, mapped to six frameworks

**Risk, privacy, and third parties**
- [Vendor Risk Framework](./vendor-risk-assessment-framework): weighted scoring and review cycles set by risk
- [Data Classification and Loss Prevention](./data-classification-dlp): four levels, channel rules, and a tuning gate before blocking

**AI governance**
- [AI Guardrails Playbook](./ai-guardrails-playbook): what the GRC manager does when the company starts using AI, with a 90-day plan and ten scenarios from shadow AI to AI agents
- [AI Impact Assessment](./ai-impact-assessment): a hiring-screening tool assessed for harm to applicants, with a fairness test and a signed decision
- [ISO 42001 Statement of Applicability](./iso-42001-statement-of-applicability): all clauses and 38 Annex A controls, with a certification readiness verdict
- [LLM Application Security Review](./llm-application-security-review): a customer chatbot with refund powers tested against the OWASP Top 10 for LLM Applications 2026
- [Canadian AI Compliance](./canadian-ai-compliance): which AI rules apply in Canada with no federal AI law, decided by twelve questions

**Resilience and response**
- [Incident Response Runbook](./incident-response-runbook): the Change Healthcare breach worked through hour by hour
- [Incident Response Plan Templates](./incident-response-plan-main): severity matrix, responsibility chart, and a tabletop exercise

**Cloud and engineering**
- [AWS Baseline and Automatic Threat Response](./aws-baseline-auto-response): Security Hub CSPM benchmarks, CloudTrail, and a GuardDuty-triggered function that isolates instances and disables stolen keys
- [AWS Continuous Compliance](./aws-continuous-compliance): Config and GuardDuty routed to one channel, with Terraform
- [IAM Access Analyzer](./iam-access-analyzer): finding unintended outside access, with a live case study
- [SDLC Risk Governance](./sdlc-risk-governance): security gates at each stage, with runnable scan scripts
- [Vulnerability Management Program](./vulnerability-management-program): register, deadlines by severity, and a remediation decision tree
- [Scan Coverage Reference](./vulnerability-scan-coverage): what each scan type can and cannot see

**Regulatory references**
- [EU Regulatory Template](./eu-regulatory-compliance-template): DORA, NIS2, EU AI Act, and CSRD
- [CPCSC Readiness Workbook](./cpcsc-compliance-template): all 97 ITSP.10.171 requirements, Level 1 attestation check, evidence register, POA&M and dashboard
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

Victor Eboh, GRC Manager | CISM, CRISC, CySA+, ISO 27001 Lead Implementer

[eboh.ca](https://eboh.ca) | [GitHub](https://github.com/ebohc) | victor@eboh.ca
