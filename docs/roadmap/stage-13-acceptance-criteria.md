# Stage 13 — Acceptance Criteria

## Required outcomes

- [ ] All seven data products have a documented purpose, accountable owner role, consumers, grain, freshness class, interface and quality expectations.
- [ ] The pipeline inventory identifies sources, ingestion pattern, cadence/trigger, priority, dependencies, outputs and failure handling.
- [ ] Batch, streaming and CDC ingestion patterns are distinguished and selected for a stated business reason.
- [ ] Source-to-target mappings connect source domains to Bronze, Silver and Gold datasets and named data products.
- [ ] The payment-event flow references the committed Stage 12 contract rather than redefining its schema.
- [ ] Orchestration dependencies, backfills, late arrivals, retries, checkpoints and replay boundaries are documented.
- [ ] Financial controls cover currency, integer minor units, ledger balancing, duplicate prevention and source-to-target reconciliation.
- [ ] Security, privacy, retention and access are designed into the pipeline path and respect Stage 14 governance decisions when completed.
- [ ] Operational ownership, monitoring signals, alert severity and runbook entry points are documented.
- [ ] Proposed service objectives are reconciled with Stage 7; no conflicting SLA/SLO/RTO/RPO is introduced.
- [ ] Local development constraints are explicit: DuckDB + Parquet is a demonstration, not Iceberg or an enterprise-scale benchmark.
- [ ] Diagrams and CSV registers agree with the prose documentation.

## Review evidence

The reviewer should be able to trace a synthetic cross-border payment from its producer and Stage 12 event contract through ingestion, Bronze, Silver, fraud/AML enrichment, Gold product outputs, consumer delivery, reconciliation and operational recovery.

## Exit decision

Stage 13 is complete when the design is approved by the relevant data-product owners, source-system owners, platform architecture, security/privacy, risk/compliance and operations representatives. Any unresolved decision must be recorded with an owner and due date before Stage 16 implementation.
