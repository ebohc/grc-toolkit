# Security Due Diligence for Acquisitions

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

What to check before buying a company, how the findings change the deal, and what must happen in the first 100 days so the target's weaknesses do not become the buyer's.

**[Download the workbook (.xlsx)](./Acquisition_Security_Due_Diligence.xlsx)**

The buyer (Meridian Retail Co.) and the target, a small online furniture retailer, are fictional.

## Why this matters

An acquisition joins two networks before anyone has fully checked the weaker one. The [Change Healthcare breach](../incident-response-runbook) began on a remote access portal without MFA, at a company acquired less than two years earlier. Security diligence is how the buyer finds that portal before it is theirs.

## What the assessment found

The target scored 3.15 out of 5, rated **Elevated**.

| Area | Finding |
|---|---|
| Remote access | MFA on email, but not on the remote desktop gateway the warehouse uses |
| Card data | Hosted payment page, but the PCI DSS attestation expired 4 months ago |
| Personal data | 40,000 customer records in a shared drive, with no data inventory |
| Security leadership | No security owner. The IT manager covers it part-time |

## How findings change the deal

Security findings belong in the deal terms, not only in a report filed after closing. At an Elevated rating the recommendation is:

- a specific indemnity for breaches that happened before closing
- part of the price held back until the PCI DSS attestation is renewed
- $60,000 budgeted for the first 100 days of security work

## Judgment calls worth explaining

**A missing answer is a red flag.** A target that cannot say whether MFA covers remote access usually does not know. Evidence is required, not a yes.

**Check the scope of every certificate.** A SOC 2 report or ISO 27001 certificate that excludes the systems being bought proves nothing about them.

**No network connection on day one.** The target stays separate until the Connection Gate is met. Two items are still open, so the gate says Hold.

**Day one is about access.** MFA on the gateway, admin password resets, and removal of departed staff accounts come first, because those are how an attacker already inside the target would move into the buyer.

## What is in the workbook

| Tab | Use |
|---|---|
| Overview | The question, why it matters, the one rule |
| Diligence Questions | Eight questions with evidence to request and red flags |
| Risk Score | Eight weighted areas with an automatic rating |
| Day 1 to 100 | Nine actions in order of risk, with owners and status |
| Connection Gate | Six conditions with an automatic connect or hold result |

Blue cells are inputs. Everything else calculates.

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [GitHub](https://github.com/ebohc)
