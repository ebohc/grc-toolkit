# Control Testing Method

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

How a GRC team tests its own controls the way an external auditor will, before the auditor does: sample sizes, test scripts, attribute testing, judging exceptions, and evidence standards.

**[Download the workbook (.xlsx)](./Control_Testing_Method.xlsx)**

The company (Meridian Retail Co.) and its test results are fictional. Sample sizes follow ranges commonly used by external auditors. Your auditor's methodology wins where it differs, so agree it before testing starts.

## Why test before the auditor does

A finding caught in your own testing costs a fix. The same finding caught by the auditor costs a fix, an exception in the report, and a conversation with every customer who reads that report. The [audit readiness runbook](../audit-readiness-runbook) puts internal testing in Phase 5. This project is how that phase is done.

## Design and operation are different tests

A design test asks whether the control would stop the risk if it ran. An operating test asks whether it ran, every time, across the whole period. SOC 2 Type II and SOX test both. Many internal programs check design, find a well-written procedure, and call the control effective.

## A worked example

The change approval control (C-CHG-01) requires approval before any production deployment.

1. **Population:** every deployment in the period, from the deployment log, reconciled to the change ticket system so nothing is missing.
2. **Sample:** 25 deployments, spread across the period.
3. **Attributes:** a ticket exists, someone other than the author approved it, the approval came before deployment, and test evidence is attached.
4. **Result:** one exception. A change was approved 40 minutes after it went live, during an outage.
5. **Judgment:** the outage followed the defined emergency process. Testing 15 more changes found no further exceptions. Conclusion: effective, with the exception noted.

Without step 5, one exception in 25 can be read either way. Writing down the reasoning is what makes the conclusion hold up.

## Judgment calls worth explaining

**The population matters more than the sample.** A perfect sample from an incomplete list proves nothing. Every script names where the full population comes from and how it is checked for completeness.

**GRC pulls the evidence, not the control owner.** Evidence curated by the person whose control is being tested is the first thing an auditor questions.

**One exception means look further.** The method tests more items after a first exception. A second exception means the control is not effective, and a deficiency is raised.

**Screenshots are weak evidence.** A screenshot shows one moment. A system report with timestamps across the period shows the control ran.

## What is in the workbook

| Tab | Use |
|---|---|
| Overview | Design versus operation, sample sizes, the rule about populations |
| Sample Sizes | Ranges by how often a control runs |
| Test Scripts | Four controls with population source, attributes, and sample size |
| Test Results | 25-item attribute test with automatic exception count |
| Exception Evaluation | Expanded sample and a suggested conclusion |
| Evidence Standards | What acceptable and unacceptable evidence looks like |

Blue cells are inputs. Everything else calculates.

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [GitHub](https://github.com/ebohc)
