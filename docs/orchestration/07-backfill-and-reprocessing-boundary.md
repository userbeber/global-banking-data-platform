# 07 — Backfill and reprocessing boundary

Airflow has native backfill functionality, but do not run it against the current Stage 16 DAG. The current pipeline reads the next available Kafka records, not a specified business-date partition. Its Silver/Gold object keys are run-scoped. Re-running the same date range would not guarantee deterministic partition replacement or idempotent aggregate results.

The included `backfill-plan.py` validates a date range of at most 31 days in the past and prints a planning-only JSON record. It does not execute an Airflow backfill. The policy is explicit: execution remains disabled until Stage 23 implements an agreed business date/data interval, source partition selection, deterministic output keys, and replace/merge semantics with duplicate protection.

For a real historical recovery, use a dedicated DAG or parameterized task that receives an approved data interval, isolates backfill priority/capacity from live work, validates the contract and records a manifest for every partition.
