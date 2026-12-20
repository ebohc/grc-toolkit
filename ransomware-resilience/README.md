# Ransomware Resilience and Recovery

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

If ransomware encrypted the company's systems tonight, what comes back first, how long would it take, and has anyone proven it? This project answers those three questions with a business impact analysis, recovery tiers, a backup gap check, a restore test plan, and pre-agreed decisions for the first 72 hours.

**[Download the workbook (.xlsx)](./Ransomware_Resilience.xlsx)**

The company (Meridian Retail Co.), its costs, and its test results are fictional.

## Why this follows the board report

The top risk in the [Executive Risk Report](../executive-risk-reporting) is ransomware stopping order processing beyond the recovery target. The board was asked for $85,000 to test a full restore. This project is the work behind that request: which systems, what the test proves, and what is still unproven.

## What the first pass found

| Finding | Why it matters |
|---|---|
| Only 2 of 4 tier-1 systems meet the recovery standard | The other two failed a restore target or have never been restored |
| Payment integration took 2.5 hours to restore against a 2-hour target | The target was set on paper and the first test missed it |
| Store point-of-sale servers have never had a full restore | The recovery time for in-store sales is a guess |
| The support platform is vendor-managed with no copy of its own | Recovery depends on a contract nobody has read for backup terms |

## Judgment calls worth explaining

**The identity provider comes back first.** Most recovery plans list it last, as infrastructure. Nothing else can be restored or used without it, so it gets the shortest target of any system: one hour.

**A backup that reports success has not passed.** A restore test passes only when the system works for users inside its recovery target. The full tier-1 test processes 50 orders end to end, from the website to the warehouse.

**Assume the backup admin account is stolen.** Modern ransomware groups delete backups before they encrypt. One test uses stolen backup credentials on purpose and checks that the immutable and offline copies survive.

**Decide authority before the incident.** The Decisions tab names who decides each call in the first 72 hours: shutting down the network, restoring or waiting for forensics, answering a ransom demand, and telling regulators. Arguing about authority during an outage costs hours.

**Paying is a separate decision from recovering.** Backups that are proven to work make the ransom question about data exposure, not about getting systems back. The [Change Healthcare analysis](../incident-response-runbook) shows that payment did not stop the stolen data being offered for sale again.

## What is in the workbook

| Tab | Use |
|---|---|
| Overview | The question, the board link, how the tabs connect |
| Business Impact | Nine processes with hourly cost, downtime limits, data loss tolerance, and automatic tier |
| Recovery Tiers | Backup and test rules per tier |
| Backup Coverage | Seven systems checked against their tier, with automatic gap findings |
| Restore Tests | Four tests with pass criteria, timing, and yearly cost |
| Decisions | Eight decisions in the first 72 hours, with owners and the information each needs |

Blue cells are inputs. Everything else calculates.

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [GitHub](https://github.com/ebohc)
