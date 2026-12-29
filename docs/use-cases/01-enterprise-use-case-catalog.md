# 01 — Enterprise Banking Use-Case Catalog

## 1. Prioritization model

The bank has four business domains sharing one enterprise data foundation. The fraud and AML use case is the flagship because it demonstrates event ingestion, low-latency processing, governed customer and payment data, risk analytics, operational case workflows and auditability. The other use cases demonstrate reuse across customer, credit and finance domains.

Priority labels: P0 = platform/flagship foundation; P1 = next strategic capability. Delivery order is a portfolio proposal and may be changed by approved business priorities.

## 2. Use-case catalog

| ID | Use case | Business decision / outcome | Data inputs | Processing pattern | Primary data product | Priority |
|---|---|---|---|---|---|---|
| UC-FR-01 | Real-time cross-border payment risk monitoring | Decide whether a payment needs additional review under approved policy | Payment events, customer risk profile, account, device/channel context, watchlist reference data, FX reference data | Event streaming, enrichment, rules/score, alert generation | `dp_payment_risk_decisions` | P0 |
| UC-AML-02 | AML alert triage and investigation analytics | Prioritize and evidence suspicious activity for authorized investigators | Payments, account/customer relationships, alerts, case events, approved reference data | Streaming plus batch aggregation and relationship analysis | `dp_aml_alerts_and_cases` | P0 |
| UC-C360-03 | Global Customer 360 and identity resolution | Present an authorized, consolidated view of party, accounts, products and relationships | Core banking, CRM, onboarding/KYC, customer service and product systems | Batch/CDC ingestion, identity resolution, survivorship and golden record | `dp_customer_360` | P1 |
| UC-CR-04 | Credit portfolio and early-warning monitoring | Identify exposures requiring credit-risk review and monitor portfolio health | Loan origination, servicing, repayment, collateral, bureau/reference feeds and GL | CDC/batch, feature calculation, risk aggregation | `dp_credit_risk_exposures` | P1 |
| UC-FIN-05 | Multi-entity financial consolidation and reconciliation | Reconcile source ledgers, translate currencies and prepare governed group reporting | General ledger, subledgers, entity hierarchy, account mapping and FX rates | Batch, reconciliation, aggregation and controlled publication | `dp_financial_consolidation` | P1 |
| UC-DP-06 | Data product health and control monitoring | Detect stale, incomplete, invalid or unavailable data products and trigger response | Pipeline telemetry, catalog metadata, quality results, lineage and access logs | Scheduled and event-driven control monitoring | `dp_data_product_health` | P0 |

## 3. UC-FR-01 — Real-time payment risk monitoring

### Trigger
A synthetic payment event is accepted by the simulated payment source and published to the event stream.

### Main flow
1. Validate event envelope, event identifier, schema version, currency and required payment attributes.
2. Persist the immutable source event in the raw/Bronze zone with source and ingestion metadata.
3. Deduplicate using a stable event identity and idempotency policy.
4. Enrich with authorized, current customer/account risk context and relevant reference data.
5. Evaluate approved demo rules and/or a documented demonstration risk model.
6. Emit a versioned decision with risk band, reasons, rule/model version, event timestamp and correlation ID.
7. Route an alert to the synthetic case workflow when policy requires review.
8. Persist the decision and lineage evidence for audit and evaluation.

### Outputs
Payment risk decision, alert record, decision reason codes, evaluation features permitted for the demo, and operational telemetry.

### Success measures
KPI-FR-01 through KPI-FR-07, plus freshness and data-quality metrics for the source products.

### Failure and exception paths
Invalid events are quarantined with a reason; duplicate events do not create duplicate financial decisions; stale enrichment is flagged; unavailable dependencies follow documented timeout/fallback policy; processing retries are idempotent; no automated action may bypass the bank's approved payment and compliance controls.

## 4. UC-AML-02 — AML triage and investigation analytics

### Trigger
A rule or approved model generates a synthetic AML alert, or a batch analytical scenario identifies an activity pattern for review.

### Main flow
1. Receive alert and preserve the originating rule/model and reference-data versions.
2. Link alert to relevant customer, account, transaction and relationship identifiers using governed keys.
3. Build an investigator view with temporal context and source lineage.
4. Assign priority and queue according to the approved demo policy.
5. Capture investigator actions and disposition as separate case events.
6. Track ageing, required evidence, escalation and filing-related workflow milestones.
7. Produce operational reporting with unresolved cases clearly distinguished from closed outcomes.

The platform does not assert that an alert proves criminal conduct. Filing decisions and regulatory deadlines belong to authorized Compliance roles and jurisdiction-specific policy.

## 5. UC-C360-03 — Global Customer 360

1. Ingest party and relationship changes from simulated core banking, CRM and onboarding sources.
2. Validate source identity attributes and contract version.
3. Normalize formats without destroying original source values.
4. Generate candidate matches using explainable synthetic matching rules.
5. Apply deterministic matching only where policy allows; route uncertain matches for manual review.
6. Create versioned golden records and source-to-golden survivorship evidence.
7. Publish role-filtered customer profile views with attribute-level lineage and residency controls.

## 6. UC-CR-04 — Credit risk monitoring

1. Ingest loan, repayment, collateral and borrower changes.
2. Reconcile facility and borrower identities across source systems.
3. Calculate balances, days past due, utilization and early-warning features as of a defined date.
4. Apply synthetic demo policies/model outputs with version and feature lineage.
5. Publish portfolio and facility-level risk data products.
6. Monitor completeness, freshness, model calibration and exposure aggregation.

## 7. UC-FIN-05 — Financial consolidation

1. Ingest journal and ledger extracts with source control totals.
2. Validate accounting period, legal entity, account mapping, currency and debit/credit semantics.
3. Reconcile expected source totals and identify unmatched records.
4. Apply approved FX rate type and timestamp; preserve original and converted values.
5. Aggregate to the group reporting hierarchy and apply documented intercompany treatment in the synthetic scenario.
6. Publish controlled results with reconciliation status, calculation version and lineage.
7. Require finance sign-off before a report is labelled approved.

## 8. Cross-cutting acceptance criteria

- Every use case has a named business owner, data product owner, consumer, service expectation and escalation route.
- Each data product has a contract, schema version, quality rules, classification, retention, lineage and access policy.
- Retries and replay do not create duplicate logical outputs.
- Event time, processing time and business-effective time are distinguishable.
- Consumers can identify freshness, quality status and source lineage.
- Synthetic data is clearly labelled and contains no real personal or financial information.
- A failure produces observable, actionable telemetry and a documented recovery path.
