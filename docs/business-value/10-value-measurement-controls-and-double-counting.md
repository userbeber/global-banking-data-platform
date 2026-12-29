# 10 — Value Measurement Controls and Double-Counting Prevention

## 1. Common double-counting risks

| Risk | Example | Control |
|---|---|---|
| Same loss claimed twice | Fraud team and Payments team both claim one avoided payment loss | One Benefit ID and one Finance-approved allocation |
| Capacity treated as cash | 1,000 hours released reported as 1,000 hours of salary savings | Report hours as capacity unless spend is actually removed |
| Recovery treated as avoidance | Recovered fraud funds added to avoided-loss benefit | Keep gross loss, recovery and avoided loss separate |
| Shared platform savings duplicated | Each domain claims full retirement of one shared tool | Allocate shared benefit once using approved driver |
| Correlation claimed as causation | Loss rate drops after platform launch | Use matched cohort, phased rollout or controlled analysis where feasible |
| Denominator drift | KPI scope changes between baseline and post-launch | Version metric definition and restate comparable periods |
| Benefit without adoption | Product delivered but target process does not use it | Require active-consumer and workflow adoption evidence |
| Gross revenue presented as net | Sales uplift ignores fees, servicing or cannibalisation | Finance-approved incremental contribution margin |

## 2. Counterfactual method options

- Randomised controlled rollout where ethical, lawful and operationally feasible.
- Phased rollout with comparable regions, channels or teams.
- Matched cohort / difference-in-differences with assumptions tested.
- Interrupted time series with seasonality and policy changes considered.
- Expert attribution only as a clearly labelled lower-confidence estimate when stronger methods are not feasible.

The method must be approved by the business owner and relevant analytical, Risk and Finance functions. For financial-crime controls, experimental design must never weaken required monitoring or legal obligations.

## 3. Metric governance

Every KPI has a unique ID, version, owner, unit, numerator, denominator, grain, time window, exclusions, currency convention, late-arrival policy, source lineage and restatement rules. Definition changes require impact analysis and approval.

## 4. Data-quality dependencies

Do not calculate or publish a benefit if critical input data fails agreed completeness, timeliness, reconciliation or validity controls. Publish the quality status alongside the value metric. Missing or delayed labels should be visible, not silently treated as negative outcomes.

## 5. Audit trail

Retain input snapshot references, code/query versions, model versions, approvals, exceptions, calculation outputs and restatement history. Evidence must be reproducible by an authorised reviewer.
