# Vendor Risk Assessment Framework

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

A scoring model for third-party risk. Four weighted factors give each vendor a High, Medium, or Low rating, and the rating sets how often you review it.

---

## Download the Template

**[Vendor Risk Assessment Template (Excel)](./Vendor_Risk_Assessment_Template.xlsx)**

Enter your vendors, score them across four factors, and get automatic risk ratings.
Formulas pre-loaded. Works in Excel and Google Sheets.

---

## What's in this repo

| Folder/File | What's inside |
|-------------|---------------|
| `Vendor_Risk_Assessment_Template.xlsx` | Excel risk register with auto-scoring |
| `samples/assessment.md` | Worked assessment example (Amazon AWS) |
| `process/vendor-review-process.md` | Step-by-step vendor review workflow |

---

## How the scoring model works

Every vendor is scored across four factors:

| Factor | Column | Weight | Why |
|--------|--------|--------|-----|
| Data access | C | 40% | Drives the most breach impact |
| Integration depth | D | 30% | Determines how far a breach can spread |
| Business criticality | E | 20% | Operational exposure if vendor fails |
| Security posture | F | 10% | Certifications and questionnaire response |

Each factor is scored 1 (low risk) to 3 (high risk).
The template calculates a weighted score and assigns High, Medium, or Low automatically.

**Thresholds:**
- High: score 2.5 and above → quarterly review
- Medium: score 1.5 to 2.4 → annual review
- Low: below 1.5 → biennial review

---

## What the template includes

The Excel file has four tabs:

- **Vendor Risk Register**: live register with auto-calculated scores and portfolio summary
- **Scoring Guide**: complete 1–2–3 reference for every factor
- **Sample - Amazon AWS**: a fully worked assessment of a real vendor from public information
- **Blank Template**: 30 rows ready for your own vendors

---

---

## Judgment calls

**Certifications cannot buy a vendor out of High.** Security posture carries only 10% of the score. AWS holds every major certification and still scores 2.8, which is High. Certifications lower the chance of a breach. They do not lower the damage if one happens, and damage is what the other 90% measures.

**A three-point scale, on purpose.** Each factor is 1, 2, or 3. A five-point scale invites arguments about 3 versus 4 that change nothing. Three points force a decision: none, some, or everything.

**The rating sets the workload, not the approval.** High means a quarterly review and a SOC 2 report on file. Low means a check at renewal. The score decides where the team's hours go. Whether to sign the contract is still a business decision.

**Public information only for the sample.** The AWS assessment uses AWS Artifact and published compliance pages. Large vendors rarely answer custom questionnaires, so a review of one rests on the reports they publish.

## What a reviewer would flag

1. **A data-heavy vendor with light integration can land in Medium.** A payroll service holding every employee's government ID number scores data 3, integration 1, criticality 2, posture 2. That is 2.1, Medium, and an annual review. Most teams would call it High. A simple fix is a rule that any vendor scoring 3 on data access is reviewed at least as often as High.
2. **No fourth-party view.** The model scores the vendor, not the vendor's own suppliers. Concentration risk, such as many vendors running on one cloud region, stays invisible.
3. **Scores are self-reported by the reviewer.** Two people can score the same vendor differently. The Scoring Guide narrows that, and a second reviewer on every High rating closes most of it.

## Disclaimer

This repository contains sample assessments for educational and portfolio purposes only.
Where real-world vendors are referenced, assessments are based entirely on publicly
available information. No proprietary or confidential data is included.


---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
