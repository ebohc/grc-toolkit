# SOC 2 Audit Prep

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

Templates for a SOC 2 Type II audit, from the gap assessment 90 days before fieldwork to the last auditor request.

---

## Download the Template

**[SOC 2 Audit Prep Templates (Excel)](./SOC2_Audit_Prep_Templates.xlsx)**

Six tabs, with dropdowns, conditional formatting, and formulas already set up.

---

## What's in the workbook

| Tab | What's inside |
|-----|---------------|
| Readiness Dashboard | Readiness % for all five categories, calculated from the Evidence Tracker statuses |
| Evidence Tracker | 36 controls mapped to TSC with evidence required, owner, and status |
| Control Testing Log | 15 key controls with test procedures and sample sizes |
| Gap Assessment | 10 common pre-audit gaps with risk rating and remediation owner |
| Audit Prep Checklist | 30+ tasks across 5 phases from 90 days before fieldwork to post-audit |
| PBC Request Tracker | Track every auditor request with 48-hour response discipline |

---

## The five Trust Service Criteria

| TSC | Code | What it covers |
|-----|------|----------------|
| Security | CC | Logical access, change management, risk, monitoring, vendor risk |
| Availability | A | Uptime commitments, monitoring, backup and recovery |
| Confidentiality | C | Data classification, NDAs, secure disposal |
| Processing Integrity | PI | Complete and accurate processing, error handling |
| Privacy | P | Privacy notice, consent, DSAR, retention, disclosure |

---

## How to use this

**90 days before fieldwork**
Run the Gap Assessment tab. Fix every High risk gap before your auditor arrives.

**30 days before fieldwork**
Work through the Evidence Tracker. Every item should be Complete before 
fieldwork starts. Run the Control Testing Log internally.

**During fieldwork**
Use the PBC Request Tracker to manage every auditor request.
Respond within 48 hours. Late answers are the first thing an auditor notices about a team.

**After fieldwork**
Update the Gap Assessment with any new findings.
Track all remediation actions with owners and due dates.

---

---

## Judgment calls

**Test yourself the way the auditor will.** The Control Testing Log uses fixed samples: 25 user accounts, 10 leavers, 15 changes, 5 incidents. Pulling the same kind of sample a month before fieldwork means you find the first exception, not the auditor. That leaves time to fix the process and write down what happened, so the report shows an explained exception and a corrected control instead of a surprise.

**Every request maps to the criterion it is tested under.** Each PBC request carries the same SOC 2 criterion as its test in the Control Testing Log. When the two disagree, the auditor's request list and your evidence folders stop lining up, and people spend fieldwork hunting for files that exist.

**The gaps listed are the ones that become exceptions.** The Gap Assessment example is built from the usual failures: MFA on admins only, leavers kept active for days against a 24-hour standard, emergency changes with no ticket, and backups that were never restored. Each one is cheap to fix 90 days out and expensive to explain during fieldwork.

**48 hours on every request.** Slow answers stretch fieldwork and draw follow-up questions. A team that answers fast is easier to trust on everything else.

## What a reviewer would flag

1. **Point-in-time evidence.** The tracker records evidence once. A Type II report covers the whole period, so a screenshot from the last month says nothing about the first eleven. System exports with dates, such as the [AWS evidence approach](../aws-soc2-evidence-collection), are stronger.
2. **Sample sizes are fixed.** They suit a 12-month period with a mid-sized population. A smaller company with 6 leavers tests all 6. Agree sample sizes with your auditor before you test.
3. **Testing is weighted to Security.** 13 of the 15 control tests are Common Criteria and 2 are Availability. Confidentiality, Processing Integrity, and Privacy have evidence items but no tests. Most first reports cover Security alone, which is why. Add tests for the others before you add them to the report scope.

## Disclaimer

These templates are based on real SOC 2 audit workflows and adapted for 
educational and portfolio use. Review and tailor to your specific audit 
scope, system boundaries, and auditor requirements before operational use.


---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
