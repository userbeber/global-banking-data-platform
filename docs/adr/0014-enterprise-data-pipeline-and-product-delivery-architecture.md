# ADR-0014: Enterprise Data Pipeline and Data-Product Delivery Architecture

- **Status:** Proposed for architecture review
- **Decision stage:** Stage 13 — Design Data Pipelines and Data Products
- **Related decisions:** Stage 9 enterprise architecture; Stage 10 data models; Stage 11 lakehouse storage; Stage 12 data contracts; Stage 7 service reliability objectives

## Context

The Global Banking Group must integrate batch records, change data capture (CDC), and high-value payment events across regions while supporting trusted customer, payment, fraud, AML, credit, finance and regulatory data products. The design must support auditability, replay, schema evolution, data quality, privacy and financial reconciliation. Local development must not require paid cloud services.

## Decision

Adopt a contract-first, medallion-based pipeline architecture with clear separation between ingestion, transformation, orchestration and product serving:

1. Use batch/file/API ingestion for bounded datasets and periodic reference/portfolio snapshots.
2. Use CDC for database change propagation where source ownership and log access permit it.
3. Use Kafka-compatible durable event transport for payment lifecycle and risk signals requiring event-driven processing.
4. Preserve source evidence in Bronze; standardize, deduplicate and apply conformed semantics in Silver; publish consumer-oriented Gold data products.
5. Use Apache Iceberg on object storage as the target lakehouse table format, subject to the Stage 11 decision. A Glue-compatible catalog is the target metadata layer in the AWS reference architecture.
6. Use Spark for scalable batch/stream transformations, SQL/dbt-style models for governed relational transformations where suitable, and Airflow for scheduled workflow orchestration. Long-running stream processors are managed separately from finite batch DAG runs.
7. Treat Stage 12 data contracts as the interface authority. Validate events before they enter trusted Silver/product layers; quarantine invalid payloads with traceable reasons.
8. Deliver products through governed tables, curated extracts and controlled APIs/feature interfaces according to consumer needs.
9. Keep the local proof of concept small and local: PostgreSQL fixtures, Python, DuckDB and Parquet. Do not represent it as a production Iceberg or streaming deployment.

## Consequences

### Positive

- Producers and consumers have explicit interface obligations.
- Financial events can be replayed and audited without mutating source evidence.
- Batch and streaming workloads use different operational patterns while sharing data contracts and conformed semantics.
- Data products become owned, measurable interfaces rather than anonymous tables.
- Local development can validate logic without cloud spending.

### Trade-offs and controls

- Iceberg, Kafka, Spark and Airflow add operational complexity; enable only where the workload justifies them.
- Exactly-once end-to-end behaviour cannot be assumed from a single setting. Use at-least-once delivery with idempotent writes, event keys, checkpoints and reconciliation.
- Cross-region replication, residency and recovery must follow legal and Stage 7 requirements.
- The initial laptop environment is not suitable for enterprise-scale throughput tests.

## Alternatives considered

- **Batch-only:** simpler, but insufficient for time-sensitive payment/fraud signals.
- **Streaming everything:** unnecessary cost and complexity for daily/monthly reference and regulatory workloads.
- **Direct source-to-dashboard integration:** creates tight coupling and repeated business logic; rejected.
- **One central warehouse only:** may serve analytical reporting but does not by itself provide immutable event evidence and open lakehouse patterns required by the broader design.

## Implementation notes

Stage 16 should implement one vertical slice first: synthetic payment event -> contract validation -> Bronze capture -> Silver standardization/deduplication -> Fraud Detection Intelligence output -> reconciliation and tests. Expand to remaining products only after the slice meets the agreed controls and SLOs.
