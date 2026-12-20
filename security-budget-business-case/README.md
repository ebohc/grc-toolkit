# Security Budget and Business Case

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

How to build an annual security budget, price a single request the way finance will check it, compare requests by the loss each one removes, and rank them for leadership.

**[Download the workbook (.xlsx)](./Security_Budget_Business_Case.xlsx)**

The company (Meridian Retail Co.) and all figures are fictional. Amounts are in Canadian dollars.

## Why security budgets get cut

Requests that say "best practice" or "industry standard" give a CFO nothing to weigh. Requests that say what risk leaves the register, or what cost goes away, can be compared with every other request in the company. This project writes every request the second way.

## Run and change

Next year's budget is $2.13 million. 87% is run: staff, tools, audits, testing, training, and insurance that keep today's controls working. 13% is change: the three requests that move risks or cut cost.

Splitting the two stops a common argument. Run costs are the price of staying where you are. Only change requests compete for new money.

## A business case that admits its weak point

The GRC platform costs $197,000 over three years. It saves about 700 analyst hours a year, worth $52,500.

On hours alone, it pays back in about 3.8 years, just after the 3-year contract ends. Rather than inflate the savings, the case says so, then makes the honest argument: those 700 hours take the GRC team from 93% to about 77% of its planned-work hours and delay hiring a fourth analyst. Finance sees both readings and decides.

## Judgment calls worth explaining

**Expected loss compares requests, it does not forecast.** Each investment shows the loss it removes per year: chance before, minus chance after, times the cost if it happens. The numbers are rough. Their value is putting a restore test and a payment processor contract on the same scale.

**Some controls lower cost, not chance.** The restore test does not make ransomware less likely, so it removes no expected loss in the model. Its value is proving the recovery time, which lowers the cost if it happens. Once the test runs, the cost column is updated with the measured time.

**Free requests still go on the list.** The AI tool controls cost no cash, but they take staff time and change how people work. Ranking them with the rest keeps that cost visible.

## What is in the workbook

| Tab | Use |
|---|---|
| Overview | The question, how the tabs connect, the one rule |
| Budget | Nine lines split into run and change, with totals and change share |
| Business Case | The GRC platform request with savings, net benefit, and payback |
| Risk Reduction | Expected loss removed per year and return per dollar for three requests |
| Ranking | All change requests in one order with reasons |

Blue cells are inputs. Everything else calculates.

## Related

- [Executive Risk Reporting](../executive-risk-reporting): where the three requests reach the board
- [GRC Team Operating Model](../grc-team-operating-model): the capacity figures behind the hours saved
- [GRC Platform Selection](../grc-platform-selection): the three-year cost used here

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [GitHub](https://github.com/ebohc)
