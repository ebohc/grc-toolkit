# AI Governance Program

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

How a mid-size company gets control of its AI use in 90 days, mapped to ISO/IEC 42001, the NIST AI Risk Management Framework, and the EU AI Act.

**[Download the workbook (.xlsx)](./AI_Governance_Program.xlsx)** | **[Staff AI Use Standard](./ai-use-standard.md)**

The company (Meridian Retail Co.), its systems, and its risks are fictional. ISO/IEC 42001 control titles are short paraphrases. Confirm the wording in a licensed copy before an audit.

## The problem this solves

Most companies already run AI. It arrives as a feature switched on inside a tool they bought years ago, or as a personal account an employee signed up for on a Tuesday. Nobody approved it, so nobody owns it.

Writing a policy first does not fix this. A policy covers the systems someone remembered. The program starts with an inventory, because every later step depends on it.

## Where Meridian stands after the first pass

| Finding | Why it matters |
|---|---|
| 8 AI systems found, against 3 IT knew about | Procurement, expense, and proxy data found the other 5 |
| 2 High tier systems | Candidate screening and payment fraud scoring both make decisions about people |
| 40+ staff using personal AI chat accounts | Customer data may be leaving the company. Linked to risk R3 in the [board report](../executive-risk-reporting) |
| 2 risks outside appetite | Screening bias (residual 12) and shadow AI (residual 9), against an appetite of 8 |

## How the program works

**1. Inventory.** One row per AI system or AI feature, including vendor features switched on by default. Sources: procurement records, single sign-on logs, expense claims, web proxy logs, and a 20-minute interview with each department head.

**2. Tier.** Five yes or no answers set the tier automatically. Anything matching an EU AI Act prohibited practice stops. Annex III uses, or decisions about people, are High. Customer data or EU users make a system Elevated. The rest are Standard.

**3. Assess.** High and Elevated systems get an impact and risk assessment, scored the same way as the company risk register, with the same appetite.

**4. Control.** 18 controls, each applied only to the tiers that need it. A Standard tier tool gets the 9 baseline controls, plus the supplier check if it was bought. A High tier vendor system gets all 18.

**5. Report.** Three indicators go to the board: systems in inventory, High tier systems without a current assessment, and AI risks outside appetite.

## Judgment calls worth explaining

**The internal tier is stricter than the law in one place.** The EU AI Act excludes fraud detection from its high-risk credit scoring category, so payment fraud scoring is not high-risk in law. Meridian rates it High anyway. A false flag blocks a real customer's purchase with no appeal route, and the harm is the same whatever the legal category.

**Provider or deployer decides who owes what.** Meridian builds one model (demand forecasting) and buys the rest. For bought systems it is a deployer. The vendor owes the technical documentation and conformity work. Meridian owes human oversight, monitoring, log retention, and telling people when a system decides about them.

**The screening tool is the hardest decision.** Hiring tools are an Annex III use. The obligations apply from 2 December 2027 under the dates set by Regulation (EU) 2026/1744. Meridian does not wait. It tests the tool on its own applicant data now, because a renewal decision made after the deadline is a decision with no options left.

**Blocking everything fails.** Banning AI tools pushes use onto personal phones, where the company sees nothing. Approve two tools with contract terms against training on company data, block the rest, and staff lose the reason to work around the rule.

## Framework coverage

| Area | ISO/IEC 42001 | NIST AI RMF | EU AI Act |
|---|---|---|---|
| Policy and roles | A.2, A.3 | GOVERN 1, GOVERN 2 | Art. 4, Art. 26(2) |
| Inventory | A.4.2 | GOVERN 1.6 | Art. 26 |
| Impact and risk | A.5 | MAP 1, MAP 5 | Art. 6, Art. 27 |
| Testing and monitoring | A.6.2 | MEASURE 2, MEASURE 3 | Art. 26(5), 26(6) |
| Transparency | A.8 | MEASURE 2.8 | Art. 26(11), Art. 50 |
| Suppliers | A.10 | GOVERN 6, MANAGE 3 | Art. 25 |

The full mapping is on the Control Set tab. If you already run ISO 27001, the management system clauses (context, leadership, internal audit, management review) are shared. Extend the existing ISMS. A second management system with its own calendar doubles the audit work.

## What is in the workbook

| Tab | Use |
|---|---|
| Overview | Scope, frameworks, key dates, ownership |
| AI Inventory | Eight sample systems with automatic tiering and review cycle |
| Risk Assessment | Six risks scored against the board appetite |
| Control Set | 18 controls mapped to all three frameworks, with evidence and frequency |
| Vendor Questions | Ten questions, with the answer that should stop the deal |
| Plan and Metrics | 90-day plan and three board indicators |

Blue cells are inputs. Everything else calculates.

## Key EU AI Act dates

| Date | What applies |
|---|---|
| 2 February 2025 | Prohibited practices and AI literacy |
| 2 August 2026 | Transparency duties under Article 50 |
| 2 December 2026 | Two prohibitions added by the Digital Omnibus |
| 2 December 2027 | High-risk obligations for Annex III uses |
| 2 August 2028 | High-risk obligations for AI in regulated products (Annex I) |

The Digital Omnibus also rewrote Article 4. Companies must take measures to build staff AI literacy, with no duty to guarantee a set level for any individual.

## Maintenance

Re-run the inventory every quarter, since new AI features arrive inside existing tools without a purchase order. Re-check the framework references at least once a year. NIST has said the AI RMF is under revision, and the EU AI Act has already been amended once.

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [GitHub](https://github.com/ebohc)
