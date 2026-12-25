# SOX IT General Controls Program

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

How to scope, run, and fix SOX IT general controls so that year-one gaps close before the auditor tests them: system scoping, a control matrix, segregation of duties, a gap tracker, and the annual timeline.

**[Download the workbook (.xlsx)](./SOX_ITGC_Program.xlsx)** | **[One-page summary (PDF)](https://eboh.ca/case-studies/sox-itgc.pdf)**

The company (Meridian Retail Co.) and its gaps are fictional.

## What IT general controls protect

Finance relies on systems to calculate, store, and report numbers. IT general controls are what make those systems trustworthy: who can get in, how changes reach production, how new systems go live, and whether scheduled jobs and interfaces run correctly. If these fail, the auditor cannot rely on any automated control or system report built on top, and must test far more by hand.

## From 10 gaps to 2

The first-year audit found 10 gaps. The Gap Tracker shows each fix and its date.

Eight were fixed by 30 September and closed. Two were fixed in October and November. Those fixes were real, but they had not run long enough before year end for the auditor to test them, so they came back as recommendations rather than closed items.

The lesson is about timing, not effort. A remediation cut-off agreed with the auditor in January would have closed all ten.

## Judgment calls worth explaining

**Scope follows reports, not only accounts.** The data warehouse holds no material account, but a key revenue review relies on one of its reports. That puts it in scope. Missing reports like this is one of the most common scoping errors.

**Use the service provider's report, then do your part.** Payroll runs at an outside provider. Its SOC 1 report covers the provider's controls, and lists controls the customer must run itself. Those customer controls go in the matrix.

**Accept a conflict only with a review in its place.** The platform team is too small to separate development from deployment. The conflict is accepted, and every deployment is reviewed after the fact. That review becomes a key control and is tested like one.

**Fix early in the year.** Internal testing runs each quarter, and any failure gets fixed within 30 days. A control that fails in March has time to run cleanly for the rest of the year.

## What is in the workbook

| Tab | Use |
|---|---|
| Overview | What ITGCs cover and the rule on remediation timing |
| Scoping | Seven systems with automatic in-scope decision |
| Control Matrix | 13 controls across access, change, development, and operations |
| Segregation of Duties | Five conflict pairs with users affected and mitigation |
| Gap Tracker | Ten year-one gaps, fix dates, and year-two result |
| Timeline | The year from scoping to management's report |

Blue cells are inputs. Everything else calculates.

## Related

- [Control Testing Method](../control-testing-method): how each key control is tested
- [Identity and Access Governance](../identity-access-governance): the access controls in more depth

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [GitHub](https://github.com/ebohc)
