# 04 — Scheduling and data readiness

The batch DAG is declared with an hourly schedule, `catchup=False` and `is_paused_upon_creation=True`. Do not unpause it until the upstream source schedule, event-arrival expectation, freshness SLO, on-call ownership and empty-input behavior have been agreed. An hourly schedule does not guarantee that upstream data has arrived.

The sensor uses the Stage 16 consumer group's committed offset. For each Kafka partition it reads the low/high watermarks and committed next offset. It reports ready when `high_watermark > max(low_watermark, committed_offset)`. This is a read-only metadata check: the sensor does not subscribe, poll, consume or commit offsets.

`mode="reschedule"` means the task releases its worker slot between checks. The timeout is bounded (15 minutes); expiration fails the scheduled run and should be investigated against the upstream source SLA.

The smoke DAG is `schedule=None`, so it never publishes fixtures on an automatic clock.
