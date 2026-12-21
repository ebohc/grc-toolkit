# Incident Response Plan

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

Incident response templates for every phase, from the first alert to the post-mortem, plus a ransomware tabletop you can run in two hours.

---

## Download the Template

**[Incident Response Plan Templates (Excel)](./Incident_Response_Plan_Templates.xlsx)**

Seven tabs covering every phase, from detection through post-mortem.
Formulas, dropdowns, and colour coding pre-loaded.

---

## What's in the workbook

| Tab | What's inside |
|-----|---------------|
| IR Incident Log | Record every incident from detection to closure with severity and status tracking |
| IR Playbook | Step-by-step actions across all six response phases with owners and timing |
| Severity Matrix | Classify every incident as Critical, High, Medium, or Low with response SLAs |
| RACI Chart | Who is Responsible, Accountable, Consulted, and Informed for every activity |
| Tabletop Exercise | A ransomware scenario with six facilitator injects, ready to run with your team |
| Post-Mortem Template | Complete within 5 days of every incident closure |
| Action Tracker | Every remediation action with owner, priority, due date, and status |

---

## The six phases

| Phase | Description |
|-------|-------------|
| 1: Preparation | Assign roles, define severity levels, test backups, maintain asset inventory |
| 2: Detection | Triage alerts, assign incident ID, determine scope, classify severity |
| 3: Containment | Isolate systems, preserve evidence, block threat vector |
| 4: Eradication | Find root cause, remove threat, reset credentials, verify clean |
| 5: Recovery | Restore from backup, validate operations, assess regulatory obligations |
| 6: Post-incident review | Run post-mortem, track actions, update the plan |

The six phases split NIST's single Containment, Eradication, and Recovery phase into three, because different people usually own each one. For the mapping to NIST SP 800-61 Rev. 3, see the [Incident Response Runbook](../incident-response-runbook).

---

## How to use the tabletop exercise

The tabletop tab contains a ransomware scenario with six facilitator injects.
Run it with your IR team in about two hours, no preparation needed.

1. Read the scenario overview aloud
2. Work through each inject in order
3. Record team decisions and gaps in the Notes column
4. Add gaps to the Action Tracker after the exercise

---

---

## Judgment calls

**Isolate, do not shut down.** The tabletop's second inject asks whether to power off the file server. The expected answer is no. Pull it off the network and capture memory first, because shutting down erases the evidence of how the attacker got in.

**The backup inject is the real test.** Inject 3 reveals the last restore test was 6 months ago. Most teams discover during the exercise that nobody knows the restore time. That single finding usually justifies the whole tabletop.

**One severity matrix, used by everyone.** Two people should rate the same incident the same way. The matrix ties each level to criteria, a response time, who gets told, and who leads, so the rating triggers the response instead of starting a debate.

**The post-mortem is not optional.** The last inject has someone suggest skipping it because the team is tired. The template sets a 5-day deadline after closure, because after two weeks people remember a cleaner story than what happened.

## What a reviewer would flag

1. **Severity follows business impact, not legal clocks.** A small leak of personal data can rate Medium while a 72-hour GDPR deadline is already running, or while PIPEDA's duty to report to the Privacy Commissioner as soon as feasible applies. Any confirmed exposure of personal data should start the notification assessment, whatever the severity.
2. **One scenario.** Ransomware is the right first tabletop. A compromised vendor or a business email compromise wire fraud tests different people, such as finance and procurement.
3. **No contact list.** The RACI names roles. In an incident at 2 a.m., the plan also needs names, phone numbers that work without company email, and the cyber insurer's hotline.

## Disclaimer

These templates are based on real GRC workflows and adapted for educational 
and portfolio use. Review and tailor to your organization's specific regulatory 
requirements and risk appetite before operational use.


---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
