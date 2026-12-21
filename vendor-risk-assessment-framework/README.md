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

## Disclaimer

This repository contains sample assessments for educational and portfolio purposes only.
Where real-world vendors are referenced, assessments are based entirely on publicly
available information. No proprietary or confidential data is included.


---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
