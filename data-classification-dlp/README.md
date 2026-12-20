# Data Classification and Loss Prevention

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

Four classification levels, handling rules by channel, data loss prevention rules with a tuning gate, alert triage, and a 12-week rollout.

**[Download the workbook (.xlsx)](./Data_Classification_DLP.xlsx)**

The company (Meridian Retail Co.), its rules, and its alerts are fictional.

## The order matters

Most data loss tools fail for the same reason. The company buys the tool, switches on blocking, and floods staff with false alarms. Within a month, people work around it and nobody trusts the alerts.

This program runs in a fixed order: agree what counts as sensitive, label the most sensitive data first, monitor, tune, warn, and only then block.

## Four levels, not seven

| Level | Example | Rule of thumb |
|---|---|---|
| Public | Product pages | Anyone may see it |
| Internal | Org charts | Staff only, low harm |
| Confidential | Customer records, source code | Harm if leaked |
| Restricted | Card data, SIN, bank details, keys | Severe harm or legal reporting if leaked |

More levels look thorough and get ignored. Staff need to label a document in two seconds.

## Judgment calls worth explaining

**A rule blocks only when it is accurate.** Each rule must get its false positive rate under 10% before moving from monitor to warn, and from warn to block. The SIN rule sits at 34% and stays in warn mode until tuned.

**Severity comes from where the data went, not only what it was.** An internal org chart sent to a recruiter is low severity. Source code on the public internet is high, even though code is not personal data.

**Fix the source, not just the alert.** A card number appeared in a support chat export because a customer typed it into chat. Deleting the export closed the alert. Masking card patterns in the chat widget stops the next one.

**Public AI tools are a channel.** Pasting customer data into a public AI tool is blocked like any other upload. This links to the [AI Governance Program](../ai-governance-program) and the staff AI Use Standard.

## What is in the workbook

| Tab | Use |
|---|---|
| Overview | The question, order of work, framework anchors |
| Classification | Four levels with definitions, examples, and who decides |
| Handling Rules | Seven channels against four levels |
| DLP Rules | Six rules with alert volume, false positive rate, and readiness for the next mode |
| Alert Triage | Four alerts with automatic severity and outcomes |
| Rollout | 12-week plan from classification to blocking |

Blue cells are inputs. Everything else calculates.

## Related

- [Canadian Privacy Program](../canadian-privacy-program): when a data loss alert becomes a reportable breach
- [Identity and Access Governance](../identity-access-governance): who can reach the data in the first place

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [GitHub](https://github.com/ebohc)
