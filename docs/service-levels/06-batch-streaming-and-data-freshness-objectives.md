# 06 — Batch, Streaming and Data-Freshness Objectives

## 1. Separate workload objectives

Batch completion, event-stream latency and consumer query availability are different objectives. A successful Kafka write does not prove that Spark processed the event or that the Gold data product is queryable.

## 2. Reference local profile

| Workload | Proposed local demonstration objective | Measurement point |
|---|---|---|
| Synthetic payment event stream | p95 event-to-Silver-queryable ≤ 60 seconds under the documented test load | source event time to successful Silver query |
| Fraud feature pipeline | p95 feature availability ≤ 90 seconds under documented local load | source event time to feature-store/table visibility |
| AML monitoring analytics | p95 event-to-monitoring dataset ≤ 5 minutes under documented local load | source event time to curated monitoring record |
| Customer 360 batch | Daily run completes within 30 minutes for the documented sample dataset | orchestration start to validated Gold publication |
| Finance reconciliation batch | Completes within its configured test cutoff and all control totals reconcile | scheduled start to signed reconciliation result |
| Regulatory reporting test dataset | Evidence package generated before the simulated internal deadline | run start to validated report package |

These are local acceptance targets, not production throughput commitments. Record machine specifications, dataset size, concurrency, warm/cold cache and run count with every benchmark.

## 3. Watermarks and late data

Define event-time watermark, allowed lateness and correction policy per source. A late event must not be discarded without an explicit business rule. Reprocessing must be idempotent or safely deduplicated. Published products should identify the latest complete watermark and any open late-data window.

## 4. Batch success

A run is successful only after extraction, validation, transformation, control-total checks and publication complete. A process exit code of zero is necessary but insufficient if business controls fail.

## 5. Freshness status contract

Each product should expose at least:
- `last_successful_load_at`;
- `source_watermark_at`;
- `published_at`;
- `freshness_lag_seconds`;
- `completeness_status`;
- `quality_status`;
- `is_degraded` and a reason code.

## 6. Backfill and replay

Backfills must identify the requested interval, source snapshot/offset, code version and output version. They must not silently overwrite a certified regulatory reporting snapshot. Use a controlled correction/versioning process for restatements.
