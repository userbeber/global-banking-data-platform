# 03 — Freshness, completeness and allowed lateness

These are different controls and must not be conflated.

- **Availability:** the source/topic can be queried and partitions are present.
- **Freshness:** the latest source event is within the approved lag threshold for the use case.
- **Completeness:** the source watermark guarantees that events before a specified event-time boundary are no longer expected.
- **Allowed lateness:** the agreed grace period after an interval boundary before the interval may be declared complete.

The required watermark rule in the Stage 23 policy is `source_watermark_utc >= interval_end_utc + allowed_lateness_seconds`.

The freshness threshold is intentionally null in the draft policy. Do not invent an SLO. The data product owner and source owner must approve the threshold, measurement point, business calendar, empty-window behavior and escalation route.

A high Kafka offset, non-empty backlog, successful TCP connection or successful Airflow sensor poke is not a substitute for an event-time watermark.
