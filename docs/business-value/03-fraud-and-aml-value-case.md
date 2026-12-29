# 03 — Flagship Value Case: Fraud Detection and AML

## 1. Business problem

The fictional group handles high-volume domestic and cross-border payments across multiple regions and currencies. Payment, customer, account, device, screening and case context may be distributed across operational systems. Fragmentation can delay investigation, create inconsistent views and make it harder to explain a decision.

The platform's proposed contribution is to provide governed, timely, linked data products. Fraud strategy, AML policy, investigator judgement and operational procedures remain owned by their respective business and control functions.

## 2. Data-product contribution

| Product | Contribution to the outcome |
|---|---|
| DP-001 Customer 360 | Governed customer, identity, KYC and relationship context |
| DP-002 Payment Intelligence | Payment lifecycle, route, amount, currency, status and counterparty context |
| DP-003 Fraud Detection Intelligence | Feature-ready events, risk signals, alert outcomes and model monitoring data |
| DP-004 AML Investigation Intelligence | Screening and monitoring signals, case links, dispositions and investigation evidence |

## 3. Value pathways

### A. Fraud loss reduction

A risk signal may support earlier intervention. Measure confirmed fraud losses against eligible payment exposure, segmented by region, currency, channel, product and fraud typology. Compare against a baseline and a credible control or matched cohort where feasible.

Formula:

`Fraud loss rate (bps) = confirmed fraud loss amount / eligible payment value × 10,000`

Do not infer that a higher alert count means more fraud was prevented. A prevented event is counterfactual and must be supported by a documented intervention and evidence method. Separate gross losses, recoveries, write-offs and customer reimbursements consistently.

### B. Investigator productivity

Linked customer, payment and case context may reduce time spent searching across systems.

`Median active handling time = median(active analyst minutes for closed eligible cases)`

Measure active handling time separately from queue waiting time. Do not monetise hours as cash savings unless an approved budget reduction or spend avoidance occurs. Capacity released should be reported as hours and redeployment outcome.

### C. Alert quality and prioritisation

`Confirmed-fraud yield = closed investigated alerts confirmed as fraud / all closed investigated alerts with final disposition`

Publish precision, recall or detection coverage only where the denominator and label maturity are defined. Exclude unresolved cases from final-disposition precision, and report unresolved volume separately. Monitor label delay, investigator override, false-positive burden and performance by region and customer segment to identify bias or control gaps.

### D. AML case preparation and evidence

Measure case completeness, evidence retrieval time, rework and policy-window timeliness. Do not set a target that encourages premature case closure or weakens escalation. The MLRO and Compliance functions retain authority over suspicious activity decisions and external reporting.

## 4. Illustrative scenario — not a forecast

Assume only for a spreadsheet exercise that annual eligible payment value is USD 500 billion and the measured fraud-loss rate falls by 0.2 basis points after an intervention. The gross arithmetic impact would be:

`USD 500,000,000,000 × 0.2 / 10,000 = USD 10,000,000`

This is **not** a claim that the platform will save USD 10 million. A valid business case must adjust for attribution, exposure mix, fraud typology, recoveries, customer reimbursement, false declines, control-group results, implementation costs and confidence intervals. The improvement rate and payment exposure are illustrative placeholders requiring bank evidence and approvals.

## 5. Guardrails

- Avoid claiming prevention without a documented intervention and counterfactual method.
- Do not count recoveries as avoided losses; report them separately.
- Do not count the same fraud event under both the fraud product and the payment product.
- Do not optimise alert precision at the expense of recall or required coverage.
- Segment performance and outcomes by relevant geography, channel, currency and customer cohort.
- Apply data minimisation, access control, purpose limitation, retention and regional transfer controls.
- Model outputs are decision support; authorised investigators and policy owners remain accountable.

## 6. Approval gates

Fraud, Payments, MLRO, Compliance, Privacy, Model Risk, Finance and Internal Audit review the relevant parts of the measurement design before production benefit claims are made.
