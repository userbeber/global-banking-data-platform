# 17 — Senior Data Engineer Interview Narrative

## Two-minute architecture explanation

“I designed a contract-first data-product platform for a global banking group. I separated ingestion, transformation, orchestration and serving. CDC and scheduled batch cover systems of record and periodic sources; event streaming is reserved for payment lifecycle and time-sensitive fraud signals. Raw source evidence lands in Bronze, Silver standardizes and validates events and entities, and Gold publishes seven owned data products. Stage 12 payment schemas govern producer/consumer compatibility. Critical payment and finance paths use idempotent processing, replay controls, explicit quarantine and source-to-target reconciliation. The local implementation is deliberately small and uses PostgreSQL, Python, DuckDB and Parquet; the target cloud architecture maps to object storage with Iceberg, Kafka-compatible transport, Spark and Airflow. I do not claim that the local proof of concept is production scale or a deployed Iceberg/streaming platform.”

## Strong follow-up points

**Why not stream everything?** Streaming adds cost and operational complexity. Use it where event age changes business outcomes; keep daily and close workloads as batch.

**How do you avoid duplicates?** Design at-least-once delivery, stable event identity, deduplication, idempotent writes, coordinated checkpoints and financial reconciliation. Do not assume broker-level exactly-once solves end-to-end business effects.

**How do you handle schema change?** Validate against versioned Stage 12 contracts, test compatibility in CI, notify consumers, and use a deprecation/migration window for breaking changes.

**How do you prove financial correctness?** Preserve amount precision and currency, reconcile counts and totals by lifecycle state, validate balanced journals, record FX basis and block certification when critical controls fail.

**How do you handle a late payment event?** Preserve event and ingestion timestamps, apply event-time policy, update affected aggregates or publish a correction, and retain evidence. Do not silently discard it.

**How do you size the platform?** Model peaks, bytes, keys, skew, retention, replay and query concurrency; load-test against Stage 7 SLOs in a representative environment. The laptop validates logic, not enterprise throughput.

## Evidence to show in the repository

- Stage 10 PostgreSQL models and integrity checks.
- Stage 11 DuckDB + Parquet medallion proof of concept (explicitly not Iceberg).
- Stage 12 schema versions, compatibility validator and seven passing tests.
- Stage 13 pipeline inventory, mapping register, product catalogue and diagrams.

Never claim a service is deployed or a performance/SLO target is achieved unless there is reproducible evidence.
