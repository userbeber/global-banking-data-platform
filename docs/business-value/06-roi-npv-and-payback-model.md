# 06 — ROI, NPV and Payback Model

## 1. Model inputs

Maintain an input table with: base year, forecast period, currency, inflation/escalation assumptions, tax treatment if relevant, discount rate approved by Finance, build costs by year, run costs by year, adoption ramp, gross benefits by benefit ID, confidence/realisation factor, attribution factor and timing of benefits.

Do not invent the discount rate or accounting treatment. Finance must approve them for a real investment decision.

## 2. Core formulas

`Net benefit_t = realised/forecast gross benefit_t − total cost_t`

`Cumulative net benefit_t = Σ(Net benefit_1 ... Net benefit_t)`

`ROI = (total benefits over period − total costs over period) / total costs over period × 100%`

`NPV = Σ[net cash flow_t / (1 + r)^t]`, where `r` is the approved discount rate and the timing convention is documented.

`Payback period = first period when cumulative net cash flow becomes non-negative`.

For uneven cash flows, calculate payback using period-level cash flows; interpolate within a period only if Finance approves that method. Distinguish simple payback from discounted payback.

## 3. Benefit adjustment

A forecast benefit may be modelled as:

`Adjusted benefit = gross opportunity × adoption factor × attribution factor × confidence factor × eligible scope factor`

Each factor must have a definition and evidence. Do not multiply factors mechanically if they represent the same uncertainty; document their independence or use a scenario model instead.

For avoided losses, use expected loss methodology only when Risk/Finance approve exposure, probability, severity and counterfactual assumptions. For productivity, show hours released separately from cash savings.

## 4. Illustrative arithmetic example — not an investment recommendation

The table below is deliberately fictional and is included to show the mechanics only. Amounts are USD millions.

| Year | Gross benefits | Costs | Net cash flow |
|---:|---:|---:|---:|
| 0 | 0.0 | 3.0 | -3.0 |
| 1 | 1.0 | 2.0 | -1.0 |
| 2 | 3.0 | 2.0 | 1.0 |
| 3 | 4.0 | 2.2 | 1.8 |
| **Total** | **8.0** | **9.2** | **-1.2** |

This intentionally demonstrates that gross benefits can exceed some annual costs while the total three-year cash case is still negative. It would be incorrect to advertise positive ROI from gross benefits without subtracting costs. Under these numbers, simple three-year ROI is `(8.0 - 9.2) / 9.2 = -13.0%` approximately, and cumulative undiscounted cash flow remains negative at the end of Year 3. Do not present this example as the group's forecast.

## 5. Required model views

- Gross benefits by Benefit ID and year.
- Cash-releasing savings versus cost avoidance versus capacity released.
- Build cost versus recurring run cost.
- TCO by domain, product, environment and shared platform.
- Net cash flow, cumulative cash flow, ROI, NPV and payback.
- Forecast, approved target and realised value side by side.
- Scenario and sensitivity results.

## 6. Model quality checks

- Benefits and costs use the same currency and period convention.
- Foreign exchange translation uses an approved rate source and rate date.
- No benefit appears twice under different product names.
- Shared platform costs are allocated once.
- Benefits start only after the product is adopted and the outcome can be measured.
- One-time and recurring costs are distinguished.
- Finance-approved discount and escalation assumptions are versioned.
- Model outputs reconcile to the underlying input register.
