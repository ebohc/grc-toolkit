# Identity and Access Governance

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

Joiner, mover, and leaver controls, a role catalogue, an access review plan with a quality check, privileged access rules, and a test that proves leavers lose access within 24 hours.

**[Download the workbook (.xlsx)](./Identity_Access_Governance.xlsx)**

The company (Meridian Retail Co.) and its results are fictional.

## Why this matters more than most controls

Access is tested in every SOC 2, ISO 27001, and PCI DSS audit, and it produces more findings than any other area. The causes repeat: leavers who keep access, movers who gain new access while keeping the old, and admin accounts nobody looks at. The [Change Healthcare breach](../incident-response-runbook) started with one remote access account without MFA.

## What the first pass found

| Finding | Fix |
|---|---|
| 24 of 25 sampled leavers lost access within 24 hours (96%) | One took 52 hours: a Friday termination sat in an unwatched queue. Automate the disable from the HR record |
| The ERP review covered 212 accounts in 6 minutes with no changes | Sent back to the controller with the 10 broadest accounts to confirm one by one |
| 4 of 15 systems are overdue for review | Reviewers named, dates reset, and overdue reviews reported monthly |

The 96% is the same figure the [Executive Risk Report](../executive-risk-reporting) shows the board. This test is where it comes from.

## Judgment calls worth explaining

**HR is the only trigger.** Access changes start from an HR event, not from someone emailing IT. If HR does not know a person moved, nobody removes the old access.

**Movers lose before they gain.** Old role access is removed in the same change that grants the new. Adding access on top is how a five-year employee ends up with the access of four jobs.

**A review that changes nothing is a warning sign.** The Review Results tab flags any review of 100 or more accounts that took under 15 minutes and changed nothing. Auditors test the quality of reviews, not only whether a review happened.

**Admin access expires.** Admins request it for a task and it ends within 8 hours. Standing admin rights are the first thing an attacker looks for after getting in.

**Fix the process, not the person.** The 52-hour leaver was not one analyst's mistake. A human queue sat between HR and the identity provider, so the fix removes the queue.

## What is in the workbook

| Tab | Use |
|---|---|
| Joiner Mover Leaver | Five lifecycle events with trigger, deadline, steps, evidence, and owner |
| Role Catalogue | Default access by role across seven systems |
| Review Plan | 15 systems with tier, reviewer, frequency, next due date, and status |
| Review Results | Change rate and a quality flag for each completed review |
| Privileged Access | Six rules for admin and service accounts, mapped to ISO 27001, SOC 2, and PCI DSS |
| Leaver Test | 25 leavers with hours to disable and the pass rate |

Blue cells are inputs. Everything else calculates.

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [GitHub](https://github.com/ebohc)
