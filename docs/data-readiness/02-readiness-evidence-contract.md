# 02 — Readiness evidence contract

The Stage 23 evaluator accepts a JSON evidence document. It is deliberately independent of live connections so that policy logic can be unit tested without consuming Kafka messages.

## Required fields

- `source_system`, `topic`, `consumer_group`.
- `interval.start_utc` and `interval.end_utc`, both explicit UTC timestamps.
- `evaluated_at_utc` and authoritative `source_watermark_utc`.
- `expected_partition_ids` sourced from topic metadata.
- One `partitions[]` item per expected partition, with low/high watermarks, interval start/end offsets and the consumer group's committed next offset (or null for an uninitialized group).
- `latest_event_time_utc` when freshness policy is configured.

## Offset semantics

`interval_start_offset` and `interval_end_offset` are Kafka offsets for the requested event-time interval. `interval_end_offset` is exclusive. Each range must lie inside `[low_watermark, high_watermark]`. When offset alignment is required, the committed next offset must equal the planned interval start. For a group with no committed offset, the effective start is the low watermark, subject to retention and approved first-run policy.

The current Stage 16 consumer does not yet consume to a per-partition end-offset boundary. Therefore this evidence is suitable for readiness planning only; it is not sufficient to start the existing pipeline.

## Watermark semantics

The source watermark must be an authoritative completeness signal from the producer/source contract. A Kafka high watermark is a log offset boundary, not an event-time completeness watermark. A consumer backlog count is not proof of completeness. No source watermark producer is included in this foundation package; Stage 23 must agree and implement one before authorizing interval execution.

## Example

See `examples-readiness-evidence.sample.json`. It is illustrative synthetic metadata; it is not fetched from the local cluster and must not be used as evidence for a real run.
