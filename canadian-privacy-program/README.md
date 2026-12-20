# Canadian Privacy Program

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

A privacy program for a Canadian retailer under PIPEDA and Quebec's Law 25: a data map, impact assessment screening, breach assessment and register, and request tracking.

**[Download the workbook (.xlsx)](./Canadian_Privacy_Program.xlsx)**

The company (Meridian Retail Co.) and its incidents are fictional. This is a practitioner's program design, not legal advice. Status of the law checked in December 2026.

## Where Canadian privacy law stands

PIPEDA is still the federal private-sector law. Bill C-36, which would replace its privacy rules with the Protecting Privacy and Consumer Data Act, was introduced on 15 June 2026 and has not passed. Build to PIPEDA today and track the bill each quarter.

Quebec's Law 25 is stricter in several places, so a company with Quebec customers or staff builds to it company-wide. Running two standards inside one company costs more than meeting the higher one everywhere.

## The two breach tests, side by side

| | PIPEDA | Quebec Law 25 |
|---|---|---|
| What triggers reporting | A real risk of significant harm | A risk of serious injury |
| Who gets told | Privacy Commissioner of Canada and affected individuals | Commission d'accès à l'information and affected individuals |
| Records | Every breach of security safeguards, kept 24 months | A register of every confidentiality incident |
| How risk is judged | Sensitivity of the information and probability of misuse | Similar factors, with the privacy officer consulted |

Both laws require a record of every incident, reportable or not. Regulators review those records to check the reasoning behind each decision not to report. A register with a one-word "not reportable" and no reason fails that review.

## Judgment calls worth explaining

**The score suggests, the privacy officer decides.** The breach tool multiplies sensitivity by probability of misuse. Two sample incidents score 3 and would trigger escalation, yet both stay "record only": one involved strong encryption with the key held elsewhere, the other a written deletion confirmation. The register records why. A tool that decides on its own will be wrong on exactly the cases regulators ask about.

**Criminal intent raises probability.** The phishing case (B-03) involves less sensitive data than the payroll mix-up (B-04), but it is reportable and the payroll case is not. An attacker who chose to look at 1,200 customer profiles is far more likely to misuse them than an accountant who confirmed deletion.

**One trigger for impact assessments.** Law 25 requires an assessment for new or overhauled systems that handle personal information and before information leaves Quebec. Meridian uses the same screening for every project in every province. Seven questions, and one "yes" means a full assessment.

**Retention is set per activity.** Store video keeps 30 days, applicant files one year, payroll seven years after employment ends. A single company-wide retention period is either too long for some data or too short for tax records.

## What is in the workbook

| Tab | Use |
|---|---|
| Overview | Laws in scope, current reform status, privacy officer, breach rules |
| Data Map | Eight activities with sensitivity, consent type, transfers, retention, and review cycle |
| PIA Screening | Seven trigger questions with an automatic result |
| Breach Assessment | Four worked incidents scored on sensitivity and probability of misuse |
| Breach Register | Every incident with notification dates and an automatic keep-until date |
| Requests | Access, correction, and deletion requests against a 30-day deadline |
| Program Checklist | Ten requirements with evidence and status |

Blue cells are inputs. Everything else calculates.

## Related

- [Incident Response Runbook](../incident-response-runbook): the security side of the same incidents
- [AI Governance Program](../ai-governance-program): automated decisions and AI vendors that handle personal data
- [Vendor Risk Framework](../vendor-risk-assessment-framework): contract protection for vendors on the Data Map

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [GitHub](https://github.com/ebohc)
