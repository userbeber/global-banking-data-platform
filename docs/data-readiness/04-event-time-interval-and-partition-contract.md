# 04 — Event-time interval and partition contract

## Technical baseline

The Stage 12 payment event schema contains `occurred_at` as an RFC 3339 date-time. For the local synthetic exercise, timestamps are normalized to UTC and intervals use `[start_utc, end_utc)` semantics.

The technical development partition key may be `event_date=YYYY-MM-DD` derived from UTC `occurred_at`. This is not an approved banking business date. A formal business date needs a named business owner, banking timezone, holiday/calendar source, cutoff, late-arrival rule and correction policy.

## Kafka planning

Use Kafka's timestamp-to-offset lookup per partition to identify the first offset whose record timestamp is at or after interval start and interval end. The end offset is exclusive. Capture low/high watermarks and group committed offsets in the evidence record. Planning must not call `poll`, `consume`, `commit`, `seek` on an assigned consumer, or publish messages.

Kafka timestamp lookup has edge cases (missing timestamps, empty partitions, retention truncation and producer timestamp semantics). They must be handled explicitly before this plan can be used for execution.

## Execution gap

The Stage 16 pipeline subscribes to the topic and polls a bounded number of records. It does not accept per-partition start/end offsets or stop at the interval end. Stage 23 must introduce a separately tested interval-aware consumer path before enabling date-scoped runs or backfills.
