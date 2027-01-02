# 01 — Stage 23 scope and control objectives

## Objective

Move from schedule-driven orchestration to evidence-driven, controlled execution. A run must establish what interval is requested, whether the source has completed that interval, whether the data is fresh and complete, which Kafka partitions and offsets cover it, and whether publication can be repeated safely.

## In scope

- Readiness evidence contract and UTC interval semantics.
- Source completeness watermark and allowed-lateness policy.
- Freshness policy with named ownership and approval.
- Kafka partition inventory, retention bounds, timestamp-to-offset planning and consumer-offset alignment.
- Dry-run decision and explicit authorization boundary.
- Interval-aware processing, deterministic output partition keys and idempotent publication design.
- Manifest lifecycle, reconciliation, audit evidence and operational tests.

## Out of scope

- Real payment/customer data.
- Automatic activation of the hourly Airflow DAG.
- Production business-calendar decisions without business approval.
- Exactly-once claims across Kafka and object storage.
- AWS provisioning, production database migration or PostgreSQL changes.

## Core questions before a run

1. Which exact half-open UTC interval `[start_utc, end_utc)` is requested?
2. Has the source watermark passed the interval end plus allowed lateness?
3. Is the data within the approved freshness SLO?
4. Are all expected topic partitions represented and retained?
5. Does each partition's committed next offset align with the planned interval start?
6. Are schema, duplicate, currency and reconciliation checks defined?
7. Has a human authorized the exact interval, source, environment and run parameters?
8. Can a retry or replay publish the same logical partition without corrupting existing output?

## Default decision behavior

Fail closed. Unknown, missing, stale, contradictory or unapproved evidence must not be interpreted as ready. `READY_FOR_REVIEW` is not a permit to execute.
