# Executive Risk Reporting

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

A board gives security about ten minutes a quarter. This report is built to use that time on decisions.

**[Download the workbook (.xlsx)](./Executive_Risk_Report.xlsx)** | **[One-page summary (PDF)](https://eboh.ca/case-studies/executive-risk-reporting.pdf)**

The company (Meridian Retail Co.), the figures, and the costs are fictional.

## The report on one page

**Meridian Retail Co., Q4 security risk report to the board**

We are outside risk appetite on three of our six top risks. Two of the three trace to recovery: we have not proven we can restore our most important systems, and we have no second payment processor. The third is staff use of AI tools with customer data.

| Top risk | Residual score | Appetite | Position |
|---|---|---|---|
| Ransomware stops order processing beyond the recovery target | 15 | 10 | Outside |
| Payment processor unavailable for three weeks | 12 | 10 | Outside |
| Staff enter customer data into unapproved AI tools | 9 | 8 | Outside |
| Card data enters through phone orders | 8 | 8 | Inside |
| SOC 2 report contains exceptions | 8 | 8 | Inside |
| Excess privileged access is misused | 8 | 10 | Inside |

Of eight indicators, three are green, three are amber, and two are red. The two reds are backup restore tests (85% passed, target 100%) and overdue audit findings (four open, limit three).

**Decisions we need today**

1. Approve $85,000 for a full restore test of tier-1 systems by March 31.
2. Approve $120,000 a year for a standby payment processor, or formally accept the outage risk.
3. Approve a rule that limits customer data to two reviewed AI tools.

## How I chose the eight indicators

Each one had to pass three tests. Someone can act on it this quarter. Its limit was set before the data came in. It comes out of a process we already run, so nobody assembles it by hand.

| Indicator | Source in this toolkit |
|---|---|
| Critical vulnerabilities past their deadline | [Vulnerability Management Program](../vulnerability-management-program) |
| High-risk vendors with an overdue review | [Vendor Risk Framework](../vendor-risk-assessment-framework) |
| Privileged accounts with MFA | [AWS Continuous Compliance](../aws-continuous-compliance) |
| Leaver access removed within 24 hours | [Identity and Access Governance](../identity-access-governance) |
| Controls with current evidence | [Control Testing Method](../control-testing-method) |
| Overdue audit findings | [Audit Readiness Runbook](../audit-readiness-runbook) |
| Tier-1 restore tests passed | [Incident Response Runbook](../incident-response-runbook) |
| Policy exceptions past their end date | The policy exception register |

## What I leave out, and why

- **Blocked attacks.** The number is large and goes up every year. No board decision depends on it.
- **Total open vulnerabilities.** 4,000 low findings can matter less than one critical past its deadline.
- **A single maturity score.** Moving from 3.1 to 3.3 hides which risk improved and which got worse.
- **Training completion.** Report it to management. It belongs with the board only when a failure there caused an incident.

## Setting risk appetite

Most registers score risk and stop. Without an agreed limit, every risk looks like a request for money, and leadership has no basis to say no.

The workbook sets a maximum residual score for each category on a 25-point scale. A risk above the limit has three routes: fund the treatment, change the business activity, or have a named executive accept it with an expiry date. Security recommends. The business owner decides.

I set the regulatory limit lower than the operational limit because a card data breach brings penalties and contract loss that the company cannot recover on its own schedule.

## Running it each quarter

| When | What happens | Who |
|---|---|---|
| Three weeks before | Control owners confirm indicator values | GRC |
| Two weeks before | Risk owners re-score their risks and defend changes | Risk owners |
| One week before | CISO and CFO settle the recommendations and costs | CISO, CFO |
| Board meeting | Ten minutes, decisions first | CISO |
| Within two days | Decisions, owners, and dates logged | GRC |

Show an indicator that turns red the same way you showed it green. Boards forgive bad news. They remember when a limit moved to avoid it.

## What is in the workbook

| Tab | Use |
|---|---|
| Board Summary | One page, fed by the other tabs |
| Indicators | Eight indicators with limits, trend, and automatic status |
| Top Risks | Inherent and residual scores, checked against appetite |
| Risk Appetite | Limits by category, and who can accept a risk above them |
| Decisions | Options, cost, recommendation, and the effect of waiting |

Blue cells are inputs. Everything else calculates.

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [GitHub](https://github.com/ebohc)
