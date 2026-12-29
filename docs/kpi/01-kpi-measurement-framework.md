# 01 — KPI Measurement Framework

## 1. Objective

Establish a consistent enterprise method for defining, calculating, validating, publishing, and reviewing KPIs across the Global Banking Group. A metric must have the same meaning in operational monitoring, executive reporting, analytics, and model evaluation.

## 2. Metric hierarchy

| Level | Meaning | Examples | Primary audience |
|---|---|---|---|
| Strategic outcome | Measures whether a business goal is being achieved | Net fraud loss rate; customer identity quality; close timeliness | Board, executive committee |
| Business KPI | Measures a business process or outcome | Fraud alert precision; loan early-warning coverage | Domain leadership |
| Operational KPI | Measures process execution | Investigation ageing; reconciliation completion | Operations teams |
| Data product KPI | Measures the reliability and fitness of a data product | Freshness, completeness, contract pass rate | Data product owner |
| Platform SLI/SLO | Measures technical service behaviour | Availability, p95 processing latency, recovery time | Platform engineering |

A technical metric is not automatically a business KPI. For example, Kafka consumer lag is a diagnostic indicator; it matters to the business when it causes the payment risk score or an alert to arrive late.

## 3. Required metric contract

Every approved KPI must have a record containing all fields below.

| Field | Required definition |
|---|---|
| Metric ID and name | Stable identifier and unambiguous business label |
| Business goal | BG identifier from Stage 01 |
| Use case | UC identifier from the use-case catalog |
| Purpose / decision | What decision the metric supports |
| Formula | Numerator, denominator, aggregation, and rounding rules |
| Grain | The atomic entity being counted, such as transaction, alert, account, loan, customer or ledger line |
| Population | Inclusion rules and eligible records |
| Exclusions | Explicit exclusions; never hidden in SQL |
| Time semantics | Event time, business-effective time, processing time, and reporting window |
| Dimensions | Approved breakdowns, such as region, legal entity, channel, currency, product and risk segment |
| Source of truth | Authoritative system or governed data product |
| Data owner / metric owner | Accountable business role |
| Data steward | Responsible for definition and data quality coordination |
| Refresh and latency | Batch/stream cadence and expected publication delay |
| Target and thresholds | Approved target, warning threshold and breach threshold, with effective date |
| Quality controls | Reconciliation, completeness, uniqueness, validity and freshness tests |
| Limitations | Bias, delayed labels, sampling, small denominators or known gaps |
| Version and approval | Definition version, approver, approval date and change history |

## 4. Time and cohort rules

- Store timestamps in UTC and retain the original source timezone/offset where supplied.
- Distinguish event time (when the business event occurred) from ingestion time and processing time.
- Define reporting periods using the bank-approved business calendar and the relevant legal entity timezone.
- State whether the KPI is measured by event cohort, processing date, accounting date, or case closure date.
- For late-arriving events, publish a provisional result and a finalized result only where the metric contract explicitly defines both.
- Never compare daily, monthly and rolling-window metrics without labelling the window.

## 5. Currency and regional consolidation

- Preserve original transaction currency and amount.
- Convert to a reporting currency only using an approved FX rate type, rate source, rate timestamp, and conversion convention.
- For profit and loss reporting, use the finance-approved rate policy; for transaction monitoring, preserve the transaction-time context required by the use case.
- Do not sum nominal amounts across currencies.
- Retain country, booking entity, processing entity, customer residency and data-residency attributes as separate concepts; they are not interchangeable.
- Apply legal-entity and regional filters before aggregation when policy requires them.

## 6. Statistical and control rules

- Show numerator and denominator next to rates, particularly when the sample is small.
- Suppress or flag rates with denominators below an approved minimum; do not imply stability from tiny samples.
- Use a consistent rounding policy and retain unrounded values for calculation.
- Compare like-for-like populations and periods. Explain product mix, country mix, seasonality and policy changes.
- For ML metrics, specify the label source, label maturity window, evaluation cohort, threshold, and class-imbalance treatment.
- Treat missing, unknown, pending and not-applicable as different states. Do not silently convert unknown to zero or false.
- Report metric freshness and data-quality status with the KPI value.

## 7. Proposed target governance

All targets supplied in Stage 02 are initial portfolio design proposals. Before production use:

1. Capture a baseline from a representative historical period.
2. Confirm risk appetite, business capacity, regulatory obligations and operational feasibility with accountable owners.
3. Agree a target and warning/breach threshold with an effective date.
4. Back-test the target against seasonal and regional distributions.
5. Record the approval and version the metric contract.

A target should not be selected merely because it is a round number or looks impressive in a dashboard.

## 8. Ownership model

| Role | Accountability |
|---|---|
| Executive sponsor | Resolves priority and funding conflicts |
| Business KPI owner | Approves business meaning, target and action on breach |
| Data product owner | Ensures product serves the agreed use case |
| Data steward | Maintains definitions, metadata and data-quality rules |
| Data engineering | Implements reproducible calculation and lineage |
| Risk / compliance | Approves risk methodology and relevant regulatory interpretation |
| Model risk management | Reviews model performance, limitations and validation where ML is used |
| Finance controller | Approves financial and FX measurement policy |

## 9. Metric lifecycle

Proposed → Defined → Owner-reviewed → Data-validated → Approved → Published → Monitored → Changed or Retired.

Every change to a formula, population, source, time window, target or FX convention is a controlled metric change and must be versioned. Historical results must remain explainable under the definition that applied at that time.
