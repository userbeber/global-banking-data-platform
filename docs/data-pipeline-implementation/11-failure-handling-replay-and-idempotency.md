# 11 — Failure Handling, Replay and Idempotency

## Failure cases

- Broker unavailable: producer/consumer exits with actionable error.
- Schema invalid: persist to Quarantine; do not publish to Silver/Gold.
- S3 unavailable: do not commit source offsets.
- DuckDB transform failure: keep the source unacknowledged.
- Manifest write failure: do not commit offsets.
- Offset commit failure: outputs may exist and message may replay; stable Bronze keys reduce duplicate raw objects.

## Replay

Replay should use a new consumer group or controlled offset reset only after impact analysis. Do not delete source topic data or object-store volumes as a troubleshooting step. Compare manifests and source coordinates when reconciling repeated runs.

## Guarantee

This is at-least-once processing. It is not a transaction spanning Kafka and S3 and does not claim exactly-once delivery.
