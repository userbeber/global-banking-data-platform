# 09 — Transactions, Consistency and Concurrent Writers

## Required semantics

- A table commit becomes visible only after table metadata is successfully committed by the configured Iceberg catalog/engine path.
- A job must publish a complete logical batch or fail without exposing a partial table state.
- Retries must be idempotent using stable event keys, source offsets/LSNs and batch identifiers.
- Concurrent writers require conflict detection and a defined retry/reconciliation policy.
- Readers should use a consistent table snapshot for a query or report where required.

## Banking-specific controls

- Payment and ledger records require stable business/event identifiers and source lineage.
- A financial close report must bind to an identified data snapshot, FX-rate version and transformation version.
- Late-arriving corrections must be represented with controlled updates or adjustment records; do not silently overwrite an approved historical close.
- Exactly-once business outcomes must not be inferred merely from Kafka delivery semantics. Design idempotent processing and reconcile at business-key level.

## Validation

Before production, test concurrent append/merge writers, retry after commit conflict, failed job before commit, reader isolation, duplicate event replay and recovery from an interrupted compaction job with the selected versions of Spark, Iceberg and the catalog.
