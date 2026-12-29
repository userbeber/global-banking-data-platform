# 04 — Customer, Credit and Finance Value Cases

## DP-001 Global Customer 360

**Business hypothesis:** A governed, survivorship-controlled customer profile can reduce repeated identity research and provide more consistent context to authorised service, risk and financial-crime users.

Potential measures:

- Identity resolution rate = records linked to an approved enterprise customer identity / eligible records.
- Profile completeness = active profiles meeting approved mandatory-field rules / active eligible profiles.
- Duplicate investigation effort = analyst minutes spent resolving duplicate or fragmented identities per 1,000 eligible customers.
- Customer service resolution time = median elapsed time from eligible service case opened to resolution.

Value types: productivity, customer experience, decision quality and control evidence. Do not claim revenue uplift simply because profile completeness improves. Establish an independently measurable customer outcome and attribution model.

Controls: deterministic and probabilistic match thresholds, survivorship rules, source precedence, confidence, human review for ambiguous high-impact matches, correction workflow, lineage, consent/purpose and regional privacy constraints.

## DP-005 Credit Risk Intelligence

**Business hypothesis:** Timely and reconciled exposure, facility, repayment and borrower data can improve risk monitoring and the prioritisation of reviews.

Potential measures:

- Exposure freshness = time between source event availability and approved risk view availability.
- Reconciliation coverage = exposure records reconciled to authorised source/control totals / eligible exposure records.
- Early-warning review coverage = eligible flagged exposures reviewed within the policy window / eligible flagged exposures.
- Credit data correction rate = material risk records corrected after initial publication / published material risk records.

Value types: risk monitoring, control effectiveness and productivity. A data platform does not itself improve borrower creditworthiness or guarantee lower defaults. Default rates depend on portfolio mix, underwriting, macroeconomic conditions, collections and many other factors.

Controls: as-of dates, late-arriving events, currency conversion policy, collateral and facility grain, model version, source reconciliation and Risk approval.

## DP-006 Global Financial Consolidation

**Business hypothesis:** Standardised, reconciled ledger and FX data can reduce manual consolidation work and improve close/reporting preparation.

Potential measures:

- Reconciliation completion = eligible balances reconciled and signed off by cut-off / eligible balances.
- Manual journal adjustment rate = manual adjustments / total adjustments, segmented by materiality and reason.
- Close-cycle effort = recorded staff/supplier hours for approved close activities.
- Reporting preparation duration = business days from period cut-off to approved report pack.

Value types: capacity released, cost avoidance, control quality and timeliness. Monetise capacity only if Finance approves a conversion and validates the resource consequence.

Controls: authoritative ledger, chart-of-accounts mapping, consolidation perimeter, FX rate type and timestamp, accounting period, elimination rules, adjustment approvals and immutable audit evidence.

## DP-007 Regulatory Reporting

**Business hypothesis:** Certified, traceable datasets and reconciliations can reduce repeated data preparation and strengthen report lineage and approval evidence.

Potential measures:

- Submission data lineage coverage = material reported fields with approved end-to-end lineage / material reported fields.
- Control reconciliation pass rate = control totals passing approved tolerance / controls executed.
- Report rework rate = reports requiring material post-review correction / reports submitted for approval.
- Preparation effort = documented preparation and reconciliation hours per reporting cycle.

Value types: control evidence, reduced rework and operational efficiency. Do not represent the platform as making the bank compliant. Regulatory interpretation, report sign-off and submission remain with authorised functions.

Controls: jurisdiction and reporting taxonomy versions, effective dates, source-to-report mapping, maker-checker, adjustment log, retention, approval and submission evidence.
