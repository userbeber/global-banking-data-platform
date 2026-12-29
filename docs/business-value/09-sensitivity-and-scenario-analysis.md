# 09 — Sensitivity and Scenario Analysis

## 1. Purpose

A business case is uncertain. Sensitivity analysis shows which assumptions drive the result and whether the investment remains viable under adverse conditions. Scenario analysis changes coherent groups of assumptions together; it is not a promise of outcomes.

## 2. Required scenarios

| Scenario | Adoption | Benefit realisation | Cost | Interpretation |
|---|---|---|---|---|
| Downside | Slower than plan | Lower / delayed | Higher build or run cost | Data quality, adoption or delivery difficulties |
| Base | Approved planning profile | Most supportable estimate | Expected cost | Central planning case after evidence review |
| Upside | Faster within capacity and control limits | Higher but evidence-backed | Within approved tolerance | Strong adoption and successful operational change |

Do not assign arbitrary probabilities unless there is a documented method and approved evidence.

## 3. Sensitivity variables

- Eligible transaction exposure and portfolio mix.
- Fraud-loss rate change and attribution fraction.
- Alert disposition maturity and investigator adoption.
- Handling time change and proportion of capacity actually redeployed.
- Customer identity match precision and false-match correction cost.
- Reconciliation automation coverage and exception rate.
- Product onboarding rate and active consumer adoption.
- Data retention, query frequency, compute profile and network transfer.
- Staff cost rates, vendor rates and support effort.
- Delivery delay and time until benefits start.

## 4. Recommended analysis

1. One-way sensitivity table for each material input.
2. Tornado chart ranking the inputs with greatest NPV impact.
3. Two-way table for high-impact pairs, such as adoption and benefit rate.
4. Scenario model with coherent assumptions.
5. Break-even analysis: find the minimum adoption or benefit required for approved NPV/ROI criteria.
6. Timing analysis: delay launch and benefits while retaining build and run cost.

## 5. Guardrails

- Keep the same metric definition across scenarios.
- Do not change the denominator to create a favourable result.
- Keep compliance and customer protection controls constant; they are not optional levers for improving ROI.
- Show negative outcomes and break-even conditions.
- Document who approved assumptions and when.
- Refresh scenarios when source mix, regulation, product scope or architecture changes materially.
