# 01 — Storage Architecture Decision Framework

## Decision drivers

The Global Banking Group has mixed workloads: raw source retention, CDC and event ingestion, regulatory-grade history, financial reconciliation, BI, risk analytics, feature engineering and ML training. It must preserve source evidence, support controlled data correction, and serve multiple consumers without creating one physical copy per use case.

The storage decision is assessed against:

1. ACID and concurrent write semantics.
2. Schema and partition evolution.
3. Auditability, snapshots and reproducibility.
4. Batch and streaming interoperability.
5. Open formats and engine independence.
6. Query latency and concurrency.
7. Data governance, catalog, lineage and access control.
8. Lifecycle, recovery and cross-region controls.
9. Operational complexity and skills.
10. Total cost of ownership and local learning constraints.

## Workload classes

| Workload | Examples | Principal need |
|---|---|---|
| Raw evidence | CDC extracts, payment events, source files | Immutable/append-oriented retention and provenance |
| Curated operational analytics | Current customer, account and payment states | Reliable upserts, deduplication, history |
| Financial/regulatory analytics | Ledger, balances, exposure, reconciliations | Correctness, reproducibility, controlled close |
| BI serving | Dashboards, executive reporting | Predictable SQL latency and concurrency |
| ML/AI | Fraud features, AML prioritization, credit models | Point-in-time reproducibility and feature lineage |

## Decision rule

Choose a platform by workload and control requirements, not by product popularity. A lakehouse is the shared system of record for analytical tables; a warehouse or serving cache can still be justified for specific, high-concurrency workloads. Operational systems remain authoritative for their own transactions.
