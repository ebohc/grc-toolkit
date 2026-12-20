# GRC Team Operating Model

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

How I run a GRC function of one lead and three analysts: who owns what, what happens each month, how many people the work needs, and how the team grows.

**[Download the workbook (.xlsx)](./GRC_Team_Operating_Model.xlsx)**

The company (Meridian Retail Co.) and its figures are fictional. Hours are planning estimates. Replace them with your own after one quarter of tracking.

## Why this exists

A GRC team fails in predictable ways. Two audits land in the same month. One analyst holds all the knowledge about a framework and then resigns. The lead spends the year in evidence requests and never reports risk to leadership. Headcount requests get turned down because nobody can show where the hours go.

Each tab in the workbook answers one of those failures.

## How the team is organized

| Role | Owns | Backs up |
|---|---|---|
| GRC Lead | Program plan, board risk report, PCI DSS assessment, people | Any area during audit peaks |
| Analyst: Audit | SOC 2, ISO 27001, SOX ITGC, access reviews, customer questionnaires | Risk |
| Analyst: Risk | Risk register, third-party risk, risk acceptances, PCI DSS risk analyses | Policy and AI |
| Analyst: Policy and AI | Policies, awareness, phishing, AI governance, regulatory change | Audit |

The team splits by type of work, not by framework. A framework split leaves the SOC 2 analyst overloaded in fieldwork season while the ISO analyst waits for the surveillance audit. Splitting by type spreads the peaks.

Every analyst backs up one other area, so no single resignation stops an audit.

## Judgment calls worth explaining

**GRC sets the bar. It does not fix the gap.** The charter says so in writing. A GRC team that patches servers or rewrites access rules stops being independent, and the auditor notices.

**One accountable person per activity.** The responsibility chart checks itself: any row without exactly one "A" turns red.

**The calendar is built before the year starts.** Each activity carries a load score. If a month adds up to 14 or more, something moves. SOC 2 fieldwork in February, the ISO surveillance audit in June, and the PCI DSS assessment in September never overlap.

**Capacity comes before headcount.** At current demand the team runs at 93% of its planned-work hours. That leaves almost nothing for an incident or a new regulation. Before asking for a fourth analyst, the model shows two cheaper routes: automate the monthly SOC 2 evidence pull (about 200 hours a year), or move medium-risk vendor reviews from yearly to every two years (80 hours). Leadership picks with the cost of each in front of them.

**Planned work is 75% of time, not 100%.** Meetings, email, and admin take the rest. Plans built on 100% fail by March.

**Promotion follows the work, not the calendar.** The career ladder describes what each level does. Someone doing senior work for six months is ready. Two years at the same level doing analyst work is not.

**Interviews test judgment with real scenarios.** "Walk me through what you do when an access review shows three leavers still active" separates people who have done the job from people who have read about it. A score of 1 in control testing or evidence judgment ends the process, whatever the total.

## Team rhythm

| Cadence | Meeting | Purpose |
|---|---|---|
| Weekly | 30-minute team stand-up | Blockers, audit requests due, who needs cover |
| Weekly | 30-minute 1:1 with each analyst | Their priorities, growth, and anything they will not raise in a group |
| Monthly | Risk review with control owners | Overdue fixes, new risks, owner decisions |
| Monthly | KPI review | The seven team measures on the KPIs tab |
| Quarterly | Planning | Re-check the calendar and capacity against what changed |
| Quarterly | Board risk report | See [Executive Risk Reporting](../executive-risk-reporting) |

## What is in the workbook

| Tab | Use |
|---|---|
| Charter | Mission, scope, decision rights, structure |
| RACI | 14 activities across 9 roles, with a check for one accountable person per row |
| Calendar | 21 recurring activities across 12 months, with monthly load scoring |
| Capacity | Hours per activity, available hours per analyst, and a verdict on headcount |
| KPIs | Seven team measures with automatic met or missed status |
| Career Ladder | Analyst, Senior Analyst, Lead, and Manager across six dimensions |
| Interview Scorecard | Six weighted competencies with scenario questions and a hiring threshold |

Blue cells are inputs. Everything else calculates.

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [GitHub](https://github.com/ebohc)
