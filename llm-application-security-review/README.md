# LLM Application Security Review

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

A security review of an AI customer chatbot against the OWASP Top 10 for LLM Applications 2026, from system map to go-live verdict.

**[Download the workbook (.xlsx)](./LLM_Application_Security_Review.xlsx)**

The chatbot is AI-01 from the [AI Governance Program](../ai-governance-program) inventory, after Meridian Retail Co. (fictional) gave it two tools: order lookup and refunds up to $50. Tests and results are illustrative.

## The result

| Measure | Result |
|---|---|
| Tests run | 14: 5 pass, 4 partial, 5 fail |
| Open findings | 2 critical, 2 high, 2 medium, 2 low |
| Verdict | Do not proceed. Turn off the refund tool until the critical findings are fixed |

The two critical findings: the order tool returns another customer's name and address for any valid order number, and the model can issue unlimited $45 refunds in one session.

## How it works

1. **System.** Every component, what it can reach, and how far it is trusted. Most findings come straight from this map.
2. **Threat Review.** The ten OWASP 2026 risks, each judged for this system.
3. **Test Plan.** 14 tests, described as techniques, with expected and observed results.
4. **Findings.** Severity, fix, owner and date.
5. **Dashboard.** Results and a go-live verdict that calculates from open findings.

## Judgment calls

**The fix for prompt injection is never a better prompt.** The model will be talked into things. Anything that moves money or reveals personal data is checked outside the model, by code that does not read the conversation. Refund eligibility moves into the refund service. Order lookup needs a one-time code sent to the order email.

**Tools change the risk class.** A chatbot that only answers questions is a misinformation risk. A chatbot that can refund is a fraud risk. The review was triggered by the tools, not by the model.

**Treat your own content as untrusted input.** 14 staff can edit help articles with no review, and the model treats those articles as instructions. That is a poisoning path through a trusted door.

**You own what the bot says.** A Canadian tribunal held an airline to a refund policy its chatbot invented (Moffatt v. Air Canada, 2024). Refund policy answers come from approved text, not generation.

## What a reviewer would flag

1. **No adversarial red team.** Fourteen tests cover the obvious paths. A skilled tester would find more.
2. **Agentic risks are only partly covered.** OWASP publishes a separate Top 10 for agentic applications. A bot with more tools should be reviewed against both.
3. **Vendor model risk is out of scope.** This reviews how Meridian uses the model, not the vendor's own security.

## Safe testing

Tests describe techniques, not working attack strings. Test only systems you own or have written permission to test, in a test environment.

## Need help?

I review AI applications for security and governance risk before they go live. Contact me at [victor@eboh.ca](mailto:victor@eboh.ca).

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
