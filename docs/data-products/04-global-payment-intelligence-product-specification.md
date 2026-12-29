# 04 — DP-002 Global Payment Intelligence Product Specification

## Product identity

- **Product ID:** DP-002
- **Name:** Global Payment Intelligence
- **Domain:** Payments
- **Status:** Defined; implementation pending
- **Proposed criticality:** Tier 0
- **Business owner role:** Global Head of Payments
- **Data owner role:** Payments Data Owner
- **Steward role:** Payments Data Steward
- **Technical owner role:** Payments Data Product Owner / Domain Data Engineering Lead

## Purpose and consumers

Publish a normalized, traceable view of a payment's lifecycle across initiation, validation, screening, routing, authorization, processing, settlement, return, rejection, cancellation, and exception handling. It is the shared payment-event foundation for payment operations, fraud detection, AML monitoring, finance, and authorized analytics.

## Consumer decisions

- Determine the latest known status and full lifecycle of a payment.
- Identify delayed, duplicated, rejected, returned, or exceptional payments.
- Analyze corridors, counterparties, fees, currency, processing latency, and settlement outcomes.
- Supply consistent transaction context to Fraud and AML products.
- Reconcile payment activity with settlement and finance records.

## Inputs and upstream dependencies

- Payment Processing System and payment gateway events.
- Core Banking System: debit/credit account references and posting status.
- Cross-border transfer and settlement systems.
- Customer 360: authorized party and relationship context.
- FX/reference data: currency codes, rate provenance, country and corridor mappings.
- Screening results and fraud decisions as linked signals, not as replacements for the payment's authoritative status.

## Output entities and grain

- **Payment:** one canonical payment instruction with stable payment ID and source aliases.
- **Payment Event:** one immutable lifecycle event per source event ID/version.
- **Payment Party Role:** one party-to-payment association per role (originator, beneficiary, intermediary, or other defined role).
- **Payment Leg:** one transfer leg per payment route/settlement segment where applicable.
- **Payment Status Snapshot:** latest derived status per payment and processing watermark.
- **Payment Exception:** one exception instance with type, status, owner role, and resolution event.

Do not assume that one customer, one account, one payment, and one settlement movement are interchangeable grains. Define idempotency and late/out-of-order event handling in Stage 13.

## Published interfaces

- Payment lifecycle event stream for time-sensitive consumers.
- Curated payment history and status tables for analytics and reconciliation.
- Controlled operational lookup interface only where a consumer requires it and access is approved.

## Quality expectations

- Payment identifiers are stable and source identifiers are namespaced.
- Events are deduplicated using documented event identity and idempotency rules.
- Lifecycle transitions are validated against an allowed transition model; exceptions are retained, not discarded.
- Amount, currency, sign, precision, and payment-leg relationships are valid.
- Source event time, platform ingestion time, processing time, and business date are separately available.
- Every state change has provenance and can be traced to its source event.
- Daily reconciliation compares eligible payment populations with authoritative source/settlement controls.

## Security and privacy

Use tokenized party/account references in general payment analytics. Payment data is highly sensitive. Do not ingest or expose full payment-card authentication data. Apply least privilege, purpose limitation, region-aware controls, encryption, and audited access. Sanctions and fraud attributes are published as controlled linked signals with provenance.

## Product measures

- Payment-event completeness and duplicate rate.
- Percentage of payment lifecycles reconciled to source/settlement controls.
- Event freshness and end-to-end publication latency.
- Invalid lifecycle transition rate.
- Unresolved payment exception age.
- Consumer adoption by Fraud, AML, Finance, and Payments Operations.

## Draft service hypothesis

Accepted source status events are visible to downstream consumers within 60 seconds under the defined local test workload. This is a design hypothesis, not an approved SLA; Stage 7 will set the objective and its measurement boundary.

## Failure behavior and support

Use replayable, idempotent event processing and preserve the original source event. On a source delay or reconciliation failure, expose freshness/completeness status and raise an operational alert. Do not manufacture a successful payment status from an incomplete event sequence. Payments Data Owner resolves lifecycle meaning; Payments technical owner handles product operations; fraud/AML consumers own their downstream decisions.
