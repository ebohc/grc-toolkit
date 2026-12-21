# CPCSC Readiness Workbook

**Author:** Victor Eboh, CISM, CRISC | Team Lead, Security Analyst (GRC)

A working tool for Canadian defence suppliers preparing for the **Canadian Program for Cyber Security Certification (CPCSC)**. It covers all 97 requirements in ITSP.10.171, flags the 13 Level 1 controls, and turns your answers into a readiness score, an attestation verdict, an evidence register and a plan of action.

[**Download the workbook (.xlsx)**](./CPCSC_Readiness_Workbook_v2.0.xlsx)

---

## What CPCSC is

CPCSC is the Government of Canada's cyber security certification for defence suppliers, led by Public Services and Procurement Canada (PSPC). Its requirements come from **ITSP.10.171**, the Canadian Centre for Cyber Security's adaptation of NIST SP 800-171 Revision 3.

| Level | How it is checked | Controls | Status (December 2026) |
|---|---|---|---|
| **Level 1** | Annual self-assessment | 13 | Introduced April 2026. Required in select defence contracts from summer 2026 |
| **Level 2** | External assessment by a certification body accredited by the Standards Council of Canada, plus an annual affirmation | 98 (PSPC) | Added to select defence contracts from spring 2027 |
| **Level 3** | Assessment by National Defence, plus an annual affirmation | Not final | Phased in from April 2027 to March 2028 |

Each contract states the level it needs. Sources and dates are on the workbook's Timeline and Sources tab.

---

## What's inside

| Tab | What it does |
|---|---|
| **Start Here** | How to use the workbook, the cell legend, and what it is and is not |
| **Profile and Scope** | Your organization, the level you are preparing for, and the systems that hold specified information |
| **Requirements** | All 97 ITSP.10.171 requirements. For each: what to do in plain English, the evidence to keep, the failure assessors find most often, and status, owner, target date and evidence reference |
| **Level 1** | The 13 Level 1 controls pulled from the Requirements tab, a self-check question for each, and a verdict: ready to attest or not |
| **Evidence Register** | One row per piece of evidence. Next review dates and overdue flags calculate themselves |
| **POA&M** | One row per gap, with risk, plan, owner and due date. Days overdue calculate themselves |
| **Dashboard** | Readiness by family and overall, Level 1 verdict, open and overdue actions, and evidence due for review, with a chart |
| **Families** | The 17 families in one line each, with requirement counts |
| **Timeline and Sources** | Every dated fact in the workbook, with its official source |
| **CPCSC vs CMMC** | The two programs side by side, for suppliers selling into both countries |
| **Glossary** | Plain-English definitions |

Choose Level 1 or Level 2 on the Profile tab and the rest of the workbook adjusts: at Level 1, the 84 other requirements drop out of scope and out of the score.

---

## How to use it

1. **Set the scope first.** List every system that stores, processes or sends specified information. Scope decides how much work everything else takes.
2. **Go through the Requirements tab.** Set a status for each requirement, name one owner, and give it a date.
3. **Log your evidence as you go.** If you can't point to evidence, the status is not Met.
4. **Put every gap in the POA&M.** A gap with no owner and no date stays open.
5. **Read the Dashboard.** It shows where you stand by family and whether you can attest at Level 1.

---

## Judgment calls

**Shrink the boundary before you implement.** Every system that touches specified information is in scope. Moving that information into a small, separate environment, such as a tenant used only for defence work, can cut the scope from the whole company to a handful of systems. It is usually the biggest cost decision in the program.

**Treat Level 1 as evidence, not a form.** Level 1 is a self-assessment, but it is still an attestation to the Government of Canada. The verdict says "ready" only when all 13 controls are Met, and the Evidence Register is there so every Met has something behind it.

**Score partial work honestly.** Readiness counts Met as 1 and Partially met as 0.5. A control that is mostly done still fails an assessment, so the half point shows progress without hiding the gap.

**Don't assume CMMC covers you.** Both programs build on NIST SP 800-171, but on different revisions, with different assessors. PSPC asks CMMC-certified suppliers to contact the program office, so ask before you rely on a US certificate.

## What a reviewer would flag

1. **97 or 98.** ITSP.10.171 publishes 97 requirements. PSPC describes Level 2 as 98 controls without listing them. The workbook covers the 97 published requirements and will change when PSPC publishes the Level 2 criteria.
2. **Plain English is not the official text.** The guidance, evidence and failure columns are my own summaries. Read the official requirement and its assessment objectives in ITSP.10.171-01 before you attest.
3. **Level 3 is not covered.** Its control set is not final. PSPC pages give 130+ and 200 controls in different places.
4. **No cost model.** The workbook shows the work, not the price of an external assessment or remediation.

## Disclaimer

This is an independent practitioner tool. It is not published, endorsed or reviewed by PSPC or the Canadian Centre for Cyber Security, and it is not legal advice. CPCSC is still rolling out, so confirm current requirements on the official pages before you certify.

## Licence

MIT. Free to use, adapt and share, including commercially, with the copyright notice kept.

*v2.0, updated December 2026. Replaces the v1 template, which covered families rather than individual requirements.*

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
