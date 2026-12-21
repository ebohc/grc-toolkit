# AI Impact Assessment

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

Before an AI system makes decisions about people, someone has to ask what it could do to them and sign off on the answer. This is that assessment, worked through for one real-world kind of system: a vendor tool that ranks job applicants.

**[Download the workbook (.xlsx)](./AI_Impact_Assessment.xlsx)**

The company (Meridian Retail Co.), its data and its results are fictional. The system is AI-02 from the [AI Governance Program](../ai-governance-program) inventory, where it was rated High and its risk sat outside appetite.

## The result

| Check | Result |
|---|---|
| EU AI Act | High risk (Annex III point 4, recruitment). Deployer duties apply from 2 December 2027 |
| EU fundamental rights impact assessment (Article 27) | Not owed. Meridian is a private retailer, and the use is hiring, not credit or insurance |
| Ontario job posting rule | Applies. Every public posting must say AI screens applicants |
| Quebec Law 25, s. 12.1 | Applies while the bottom 70% of applicants are rejected with no human review |
| Fairness test | Two of three pairs fail the four-fifths rule: women (0.79) and applicants 40 and over (0.71) |
| Recommendation | Proceed with conditions. Six mitigations with owners and dates |

## How it works

1. **System Profile.** What the system does, the decision it feeds, who it affects, and how much a person checks it.
2. **Applicability.** Eight yes or no questions decide which legal duties apply. The answers calculate the result.
3. **Impacts.** Six harms to applicants, scored before and after controls against an appetite of 6.
4. **Fairness Test.** Selection rates by group, with the adverse impact ratio calculated and flagged.
5. **Mitigations.** One action per harm, each with an owner and a date.
6. **Decision.** The recommendation calculates from the other tabs. The Chief People Officer signs it.
7. **Review Log.** Five triggers that force a reassessment, including any vendor model change.

## Judgment calls

**Assess it even where the law does not ask.** Article 27 is narrower than most people think. A retailer using AI to hire does not owe a fundamental rights impact assessment. The harm to an applicant who is wrongly screened out is the same either way, so the assessment happens under ISO 42001 A.5 instead.

**Severity is judged from the applicant's side.** Losing a job opportunity is routine for the business and serious for the person. Scoring it from the business side is how bias risk ends up "low".

**The four-fifths rule starts an investigation. It does not end one.** A ratio under 0.80 says look closer. A pass on small numbers proves very little. Canadian human rights law sets no fixed ratio, so the test is a screen, run every quarter.

**The fastest fix is the cheapest one.** Most of the risk comes from the bottom 70% never being seen by a person. A weekly 10% sample review and a rule that nobody is rejected on the ranking alone reduce both the legal exposure and the harm, before any vendor change.

## What a reviewer would flag

1. **The fairness data is invented.** Real self-identification data is often incomplete, and missing answers can hide the very gap you are testing for.
2. **Vendor cooperation is assumed.** Mitigation M-6 needs the vendor to disclose ranking factors. Many will not, which is itself a reason to reconsider the tool.
3. **Legal conclusions need counsel.** The Applicability tab is a first screen. GDPR Article 22 and provincial human rights law need a lawyer's view before a real decision.

## Framework mapping

| Step | ISO/IEC 42001 | NIST AI RMF | EU AI Act |
|---|---|---|---|
| Impact assessment process | 6.1.4, A.5.2, A.5.3 | MAP 1, MAP 5 | Art. 26, Art. 27 |
| Impact on individuals and groups | A.5.4 | MAP 5.1, MEASURE 2.11 | Art. 26(7), Art. 26(11) |
| Human oversight | A.9.2, A.9.4 | MAP 3.5 | Art. 26(2) |
| Monitoring and review | A.6.2.6 | MEASURE 3, MANAGE 4 | Art. 26(5) |

ISO/IEC 42005:2025 gives guidance for AI system impact assessments and is a useful companion. Clause and control numbers are references only. Confirm wording in licensed copies.

## Need help?

I help organizations run AI impact assessments, from first scoping to a signed decision. Contact me at [victor@eboh.ca](mailto:victor@eboh.ca).

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
