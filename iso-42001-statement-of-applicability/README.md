# ISO/IEC 42001 Statement of Applicability

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

A gap assessment and Statement of Applicability for an AI management system: all 26 clause requirements and all 38 Annex A controls, each with a decision, a justification, an owner and evidence.

**[Download the workbook (.xlsx)](./ISO_42001_Statement_of_Applicability.xlsx)**

Worked for Meridian Retail Co. (fictional), six weeks after it started the [AI Governance Program](../ai-governance-program).

## Where Meridian stands

| Measure | Result |
|---|---|
| Annex A controls applicable | 37 of 38 |
| Annex A readiness | 49% (8 implemented, 20 partly) |
| Clause readiness | 44% |
| Verdict | Not ready for a stage 1 audit: 7 clauses and 9 controls not implemented |

## How it works

1. **Clauses.** The 26 management system requirements in Clauses 4 to 10. None can be excluded.
2. **Annex A.** 38 controls across nine areas. For each: applicable or excluded, why, status, owner and evidence.
3. **Dashboard.** Readiness by area and a certification verdict. It says "ready for a stage 1 audit" only when no clause and no applicable control is still not implemented.
4. **Action Plan.** Gaps in priority order.

## Judgment calls

**Clause gaps come before control gaps.** Companies love Annex A because it looks like a checklist. An auditor cannot certify a management system that has no objectives, no internal audit and no management review, however many controls are in place. The action plan starts there.

**Exclude rarely, and say why in a sentence a stranger can check.** Meridian excludes one control, A.10.4 on responsibilities to customers, because it does not sell AI to anyone. The justification names the condition that would bring it back.

**Shared controls save work.** Much of A.4 and A.7 is already met by the engineering documentation for the one model Meridian builds. The SoA points to that evidence rather than asking for new documents.

**Vendor AI is the biggest exposure.** Seven of eight systems are bought. A.10.3 and A.6.2.5 (no approval gate before go-live) carry more risk than any development control.

## What a reviewer would flag

1. **Control titles are paraphrased.** Numbers follow ISO/IEC 42001:2023. Titles and intent are my summaries. Use a licensed copy for the requirement text.
2. **Partly implemented counts as half.** That is a planning measure. An auditor treats partly implemented as a finding.
3. **No ISO 27001 overlap is claimed.** Many organizations run both. Mapping shared clauses would cut the work further.

## Need help?

I help organizations prepare for ISO 42001, from the first gap assessment to stage 1. Contact me at [victor@eboh.ca](mailto:victor@eboh.ca).

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
