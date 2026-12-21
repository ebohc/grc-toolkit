# EU Regulatory Compliance Template

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

A practical compliance reference mapping four major EU regulations 
side by side, with analyst and auditor views for every requirement.

---

## Download

**[EU Regulatory Compliance Template (Excel)](./EU_Regulatory_Compliance_Template.xlsx)**

---

## Regulations covered

| Regulation | Applies to | In force |
|-----------|-----------|---------|
| DORA | Financial entities and critical ICT providers | January 2025 |
| EU AI Act | Providers and deployers of AI systems in the EU | High-risk rules: December 2027 (Annex III), August 2028 (Annex I) |
| CSRD | EU companies with more than 1,000 employees and EUR 450 million turnover, plus large non-EU groups | Most first reports cover financial year 2027 |
| NIS2 | Essential and important entities across 18 sectors | October 2024 |

---

The AI Act dates changed in July 2026, when Regulation (EU) 2026/1744 moved the high-risk obligations back from August 2026. Transparency duties under Article 50 kept their August 2026 date. CSRD scope narrowed in March 2026, when the Omnibus I Directive (EU) 2026/470 came into force.

---

## What's in each regulation tab

Every tab contains:

- **Article / Requirement**: the official regulatory reference
- **Obligation area**: the compliance domain being addressed
- **Requirement**: plain-English description of what is required
- **Analyst: What to implement**: what to build, configure, and document
- **Analyst: Evidence to maintain**: what documentation to keep
- **Auditor: Evidence requested**: what a regulator or assessor will ask for
- **Auditor: What a PASS looks like**: the exact standard required
- **Auditor: Common failures**: the most frequent reasons organisations fail
- **Review frequency**: how often the obligation must be reviewed
- **RAG status**: Green / Amber / Red dropdown with conditional formatting

---

## Additional tabs

**Regulation Map**: 22 obligation areas mapped across all 4 regulations. 
Shows where requirements overlap so you can satisfy multiple regulations 
with a single program.

**Glossary**: 31 EU-specific terms defined in plain English, including TLPT, 
double materiality, DNSH, Scope 1/2/3, essential entity, high-risk AI, 
and more.

---

## Who this is for

- **GRC analysts** preparing for DORA, NIS2, CSRD, or AI Act compliance
- **Legal and compliance teams** mapping obligations across EU regulations
- **Security managers** understanding what NIS2 and DORA require technically
- **Auditors** preparing testing procedures for EU regulatory engagements
- **Anyone** trying to understand what these regulations actually require

---

---

## Judgment calls

**Build one incident reporting process, sized for the shortest clock.** NIS2 wants an early warning within 24 hours. DORA's first notice for a major incident is due within hours of classifying it. GDPR gives 72 hours for a personal data breach. Three separate processes fail under pressure. One process with the strictest timeline satisfies all of them.

**Map before you build.** The Regulation Map shows 22 obligation areas side by side. Most overlap: risk management, incident reporting, third-party risk, governance. A company in scope for both NIS2 and DORA should run one program and keep two sets of evidence labels, not two programs.

**CSRD is in a security workbook on purpose.** It is a sustainability law, but the reported figures need limited assurance from an auditor or assurance provider. The same GRC team usually owns the controls over that data, so the analyst and auditor views apply the same way.

**Dates are kept in one place.** The AI Act and CSRD timelines both moved in 2026. Each tab states its dates in the header so one update fixes the tab.

## What a reviewer would flag

1. **Directive text, not national law.** NIS2 is a directive. Each member state writes its own law, and the details differ. Use this template to scope the work, then check the national law where you operate.
2. **The AI Act tab is the least settled.** High-risk obligations now start in December 2027 and August 2028, and the standards they depend on are still being written. Expect that tab to change again.
3. **No GDPR tab.** GDPR has no tab of its own. Most companies new to the EU need it before any of these four.

## Related resources

**[Security Frameworks Master Template](../security-frameworks-master-template/)**  
SOC 2, ISO 27001, NIST CSF, NIST 800-53, NIST RMF, PCI DSS, HIPAA, 
CIS v8.1, and ITGC, with analyst and auditor views for every control.

**[SOC 2 Audit Prep Toolkit](../soc2-audit-prep/)**  
Evidence tracker, gap assessment, and audit checklist.

**[Vulnerability Management Program](../vulnerability-management-program/)**  
Register, SLAs, and a remediation decision tree.

---

## Disclaimer

Built from real GRC and regulatory practice. Review against the 
official regulation texts and tailor to your organisation's specific 
scope before operational use. Regulations change, so check for updates.


---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
