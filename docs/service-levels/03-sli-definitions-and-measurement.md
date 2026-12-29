# 03 — SLI Definitions and Measurement

## 1. Measurement principles

SLIs must measure outcomes experienced by consumers. Infrastructure metrics (CPU, memory, container health) are diagnostic signals; they do not alone prove that a data product is usable or correct.

## 2. Core SLI catalog

| SLI ID | Indicator | Definition / formula | Unit |
|---|---|---|---|
| SLI-AV-01 | Consumer endpoint availability | Successful eligible health or consumer requests / all eligible requests × 100 | % |
| SLI-AV-02 | Time-based availability | (Eligible service minutes − unavailable eligible minutes) / eligible service minutes × 100 | % |
| SLI-LAT-01 | Event-to-queryable latency | Queryable timestamp − source event timestamp, measured per valid event | seconds; p50/p95/p99 |
| SLI-FR-01 | Data freshness | Current time − latest accepted source event time or business watermark | seconds/minutes |
| SLI-COMP-01 | Ingestion completeness | Distinct eligible source records durably ingested / distinct eligible source records expected × 100 | % |
| SLI-BATCH-01 | On-time batch completion | Eligible scheduled runs completed successfully before deadline / eligible scheduled runs × 100 | % |
| SLI-DQ-01 | Critical-rule pass rate | Passed critical quality checks / executed critical quality checks × 100 | % |
| SLI-REC-01 | Reconciliation difference | Absolute source-to-target control-total difference, with approved currency and rounding rules | Currency / count / ratio |
| SLI-REC-02 | Recovery duration | Time from declared recovery start to verified consumer service restoration | minutes/hours |
| SLI-REC-03 | Recovery point gap | Latest successfully restored committed event time compared with incident point-in-time | minutes |

## 3. Measurement details

For every SLI, define:
- eligible population and request/event identity;
- source of truth and clock synchronization;
- how duplicate, replayed, malformed and late events are treated;
- denominator exclusions and approval authority;
- aggregation window and percentile method;
- treatment of missing telemetry;
- region, product and consumer segmentation.

## 4. Event latency

For event `e`, `end_to_end_latency(e) = queryable_at(e) - source_event_time(e)`. Store source event time, ingestion time, processing start/end and queryable time separately. Use UTC timestamps for machine measurements and preserve source timezone/offset as metadata. Negative or implausible durations are telemetry-quality failures, not zero-latency successes.

## 5. Completeness and expected counts

Use source manifests, CDC offsets, sequence ranges, control totals or authoritative source counts. Do not calculate completeness using only the number of rows that arrived; the expected population must be independently established. Account for legitimate filtering, late arrivals, tombstones and source corrections through documented rules.

## 6. Quality and correctness

A high critical-rule pass rate does not prove semantic correctness. High-risk products require reconciliation to an authoritative source, business-rule validation, lineage checks and consumer acceptance. A product with missing upstream data should expose a degraded or stale status rather than silently displaying old values as current.

## 7. Missing telemetry

Missing heartbeat or measurement records are `unknown`, not `available`. The monitoring system should alert on observability gaps. SLI pipelines must themselves be monitored and periodically reconciled to source logs.
