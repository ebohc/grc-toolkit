# AI Guardrails Playbook

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

Your company is already using AI. Some of it was approved, most of it was not. This playbook is what a GRC manager does next: the first 90 days, then ten situations you will meet, each with what to do this week, the guardrails to put in place, and the evidence to keep.

**[Download the starter kit (.xlsx)](./AI_Guardrails_Starter_Kit.xlsx)**: 90-day plan, AI intake checklist, data rules, and a checklist for every scenario below.

---

## The rule behind everything

You cannot stop people using AI, and you should not try. Your job is to make the safe way the easy way. Approve good tools quickly, say clearly what data can go where, and check the uses that can hurt someone. A ban only moves AI onto personal phones, where you see nothing.

## The first 90 days

### Days 1 to 30: find out what is happening

1. **Get a sponsor.** One executive, usually the CIO or COO, who will sign the AI policy and settle disputes. Without one, every decision becomes a debate.
2. **Build the inventory.** Look in five places: procurement and expense records, single sign-on logs, web proxy or firewall logs for AI sites, browser extensions, and a 20-minute conversation with each department head. Expect to find two to three times what IT knows about.
3. **Publish interim rules in one page.** Before the full policy, tell staff three things: which tools are approved, what data must never go into any AI tool, and who to ask. Send it this month, not next quarter.
4. **Find the one use that could hurt someone.** Usually hiring, credit, pricing, or a chatbot that talks to customers. That one gets attention first.

### Days 31 to 60: put the guardrails in

5. **Approve at least two tools on business terms.** A general assistant and a coding assistant, on enterprise plans with single sign-on and a contract that bars training on your data. Give people a better option before you block the worse one.
6. **Write the AI use standard.** What staff may and may not do, in plain language. See the [Staff AI Use Standard](../ai-governance-program/ai-use-standard.md).
7. **Set data rules by classification.** Public data can go into approved tools. Confidential data only into approved tools on business terms. Restricted data, such as customer payment details or health information, goes into no AI tool without a specific approval.
8. **Create the intake gate.** No new AI tool or AI feature goes live without a short review. Put the gate where purchases and changes already pass: procurement and change management.
9. **Add AI terms to vendor contracts.** No training on your data, data location, retention and deletion, notice of model changes, and help during incidents.

### Days 61 to 90: make it stick

10. **Assess the high-risk uses.** Run an [impact assessment](../ai-impact-assessment) on anything that decides about people.
11. **Train by role.** Everyone gets 20 minutes. Developers, recruiters, support agents and managers who approve AI get role-specific training.
12. **Add AI to incident response.** Data pasted into the wrong tool, a chatbot saying something harmful, and a model producing biased results are all incidents.
13. **Report three numbers to leadership.** AI systems in the inventory, high-risk systems without a current assessment, and AI risks outside appetite. See the [board report](../executive-risk-reporting).

---

## The guardrail stack

| Layer | What it is | Owner |
|---|---|---|
| Policy | AI policy and staff AI use standard | GRC, signed by the sponsor |
| Inventory | Every AI system and feature, with an owner and a risk tier | GRC |
| Intake gate | Review before any AI goes live | GRC with procurement |
| Data rules | Which data may go into which tool | Privacy and security |
| Approved tools | Enterprise plans, single sign-on, no-training terms | IT |
| Technical controls | Block unapproved AI sites, data loss prevention on uploads, logging | Security |
| Vendor terms | AI clauses in contracts and questionnaires | Procurement |
| Assessment | Impact assessments for high-risk uses | GRC with the business owner |
| Monitoring | Sampling outputs, accuracy and fairness checks, usage reports | System owner |
| Incident response | AI-specific scenarios in the incident plan | Security |
| Training | Everyone, plus role-based | HR with GRC |

---

## Ten scenarios

### 1. Staff are already using public AI chat tools on their own accounts

**The risk:** customer data, contracts and source code are going into tools that may keep it and train on it. You have no logs and no contract.

**This week**
- Check web proxy logs for the top AI sites and count users. Do not name or punish anyone.
- Send the one-page interim rules.

**Guardrails**
- Approve a business-plan alternative with single sign-on and no-training terms.
- Once the approved tool is live, block the personal versions at the web proxy. Not before.
- Data loss prevention rules on uploads and pastes of restricted data to AI sites.

**Evidence to keep:** proxy report before and after, the interim rules email, the block rule, the approved tool contract.

**Mistake to avoid:** blocking first. People move to their phones and you lose visibility.

### 2. Leadership wants to roll out an AI assistant across the company

Examples: Microsoft 365 Copilot, Google Gemini for Workspace, ChatGPT Enterprise, Claude for Work.

**The risk:** assistants built into office suites see everything the user can see. Years of oversharing, such as a salary spreadsheet shared with "everyone", become one question away.

**This week**
- Run a sharing report on files shared with the whole company or by public link. Fix the worst before launch.
- Confirm the contract terms on training, data location and retention.

**Guardrails**
- Sensitivity labels on restricted content, so the assistant excludes or flags it.
- Pilot with one department for 30 days, sampling outputs weekly.
- Access reviews on the shared drives the pilot group uses.

**Evidence to keep:** sharing report, remediation tickets, pilot sign-off, contract terms.

**Mistake to avoid:** treating the rollout as an IT licence change. It is a permissions clean-up project with a licence attached.

### 3. A tool you already pay for switches on an AI feature

**The risk:** the vendor starts sending your data to an AI model, sometimes a third party's, under terms nobody reviewed.

**This week**
- Ask the vendor: which model, where the data goes, whether it is used for training, and how to turn the feature off.
- Turn it off until you have answers if it touches confidential data.

**Guardrails**
- A clause in renewals that requires notice before AI features are enabled on your data.
- A standing question set for AI in vendor reviews. See the [vendor questions](../ai-governance-program).
- Add the feature to the AI inventory as its own row.

**Evidence to keep:** vendor answers, the decision to enable or not, the inventory entry.

### 4. The business wants a customer-facing chatbot

**The risk:** the bot gives wrong answers you are held to, leaks other customers' data, or is talked into actions it should not take.

**This week**
- Map what the bot can read and what it can do. Anything that moves money or shows personal data needs a check outside the model.
- Tell customers they are talking to AI, at the start of every chat.

**Guardrails**
- Answers on refunds, prices and policy come from approved text, not generation.
- Identity checks before showing any order or account data.
- Human handoff on request and for any complaint.
- A security review before launch. See the [LLM Application Security Review](../llm-application-security-review).

**Evidence to keep:** system map, test results, launch approval, weekly output samples.

**Mistake to avoid:** fixing prompt injection with a better prompt. Put the control in code.

### 5. HR wants AI to screen job applicants

**The risk:** discrimination you cannot see, legal duties you may not know about, and applicants rejected by a system nobody checks.

**This week**
- Find out whether any applicant is rejected with no human review.
- Check the legal triggers: the Ontario job posting disclosure, Quebec's automated decision rule, and the EU AI Act if you hire in the EU. See [Canadian AI Compliance](../canadian-ai-compliance).

**Guardrails**
- No rejection on the AI ranking alone.
- AI disclosure in job postings and the applicant privacy notice.
- Quarterly adverse impact test on your own applicant data.
- A full [impact assessment](../ai-impact-assessment) signed by the accountable executive.

**Evidence to keep:** the impact assessment, fairness test results, posting templates, review samples.

### 6. Developers use AI coding assistants

**The risk:** source code and secrets sent to an outside service, insecure suggested code accepted without review, and licence issues in generated code.

**This week**
- Find which assistants are in use and on which plans.
- Approve one on a business plan with code retention turned off.

**Guardrails**
- Secret scanning in the pipeline, since assistants will happily suggest hard-coded keys.
- No change to existing code review: AI-written code gets the same review as human code.
- Block the assistant from repositories holding regulated data if the plan cannot exclude them.

**Evidence to keep:** approved plan settings, secret scanning reports, code review records.

### 7. Someone pasted customer data into a public AI tool

**The risk:** a privacy breach, possibly reportable.

**This week**
- Treat it as an incident. Find what data, how much, which tool, and whether the account keeps history or trains on inputs.
- Delete the conversation and, where the tool allows, request deletion from the vendor.
- Decide whether it is reportable. In Canada that turns on real risk of significant harm under PIPEDA, or risk of serious injury under Quebec Law 25. See the [Canadian Privacy Program](../canadian-privacy-program).

**Guardrails**
- An AI scenario in the incident plan.
- Data loss prevention on AI sites.
- Retraining for the team, not punishment for the person, unless it was deliberate.

**Evidence to keep:** incident record, the reportability decision and its reasoning, deletion confirmation.

### 8. A team wants an AI agent that takes actions

Examples: an agent that updates the CRM, books meetings, sends emails, or changes cloud settings.

**The risk:** an agent with broad permissions does exactly what a manipulated instruction tells it to, at machine speed.

**This week**
- List every permission the agent would hold. Cut it to the minimum.
- Decide which actions need a human to approve before they happen.

**Guardrails**
- The agent gets its own identity, never a person's account.
- Read-only by default. Write actions limited, logged and capped per day.
- Human approval for anything irreversible: payments, deletions, external emails.
- A kill switch someone can use in seconds.

**Evidence to keep:** permission list, approval rules, logs of agent actions, kill switch test.

### 9. A customer asks "how do you govern AI?" in a security questionnaire

**This week**
- Write one standard answer, approved once and reused: inventory, policy, intake gate, vendor terms, data rules, assessments, training.

**Guardrails**
- A short AI governance statement you can share under NDA, kept current.
- A link to your [ISO 42001 Statement of Applicability](../iso-42001-statement-of-applicability) if you are working toward certification.

**Mistake to avoid:** claiming controls you do not run. The customer may audit the answer.

### 10. An EU customer or regulator asks about the EU AI Act

**This week**
- Check the inventory for any system whose output is used in the EU.
- Decide your role for each one: provider if you build it, deployer if you use it.

**Guardrails**
- AI literacy measures for staff now. That duty already applies.
- Transparency for chatbots and AI-generated content.
- For high-risk uses such as hiring and credit, deployer duties apply from 2 December 2027.

**Evidence to keep:** role decision per system, literacy training records, transparency notices.

---

## What good looks like after 90 days

- Every AI system has an owner and a risk tier.
- Staff have at least two approved tools and know what data may go into them.
- Nothing new goes live without passing the intake gate.
- Every high-risk use has a signed impact assessment.
- Leadership sees three AI numbers every quarter.

## What a reviewer would flag

1. **Timelines assume a mid-size company.** A 50-person company can do this in half the time with fewer steps. A regulated bank needs more.
2. **Tool names change fast.** Check plan names and contract terms at the time you buy.
3. **This is not legal advice.** Reportability and EU AI Act roles need counsel for real decisions.

## Need help?

I help organizations put AI guardrails in place, from the first inventory to board reporting. Contact me at [victor@eboh.ca](mailto:victor@eboh.ca).

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
