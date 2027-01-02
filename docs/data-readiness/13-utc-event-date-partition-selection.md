# 13 — UTC event-date partition selection

## Purpose

Stage 23.3 introduces an offline planner that converts a validated UTC
event-time interval into technical UTC calendar-day partition segments.

The source event-time field is `occurred_at`. The technical partition key is
`event_date=YYYY-MM-DD`.

This partition key is derived from UTC event time. It is not an approved
banking business date and must not be used as one without a separate,
formally approved business calendar and timezone policy.

## Input contract

The planner accepts:

- `start_utc`: inclusive interval boundary.
- `end_utc`: exclusive interval boundary.
- Explicit UTC offset (`Z` or `+00:00`).
- Millisecond precision, consistent with Kafka timestamp precision.
- Non-negative Unix epoch timestamps.

The interval must satisfy `end_utc > start_utc`.

Intervals use half-open semantics: `[start_utc, end_utc)`.

## Partition selection algorithm

For each UTC calendar date intersected by the requested interval:

1. Derive the UTC date from the current interval cursor.
2. Calculate that date's UTC midnight and the following UTC midnight.
3. Clip the requested interval to those day boundaries.
4. Emit one `event_date=YYYY-MM-DD` partition segment.
5. Advance the cursor to the exclusive end of that segment.

The algorithm stops when the cursor reaches the requested exclusive end.

Consequences:

- An interval ending exactly at midnight does not include the date beginning
  at that midnight.
- An interval beginning exactly at midnight includes that date when the
  interval has positive duration.
- Leap days and month/year boundaries follow the UTC calendar.
- Segments are ordered, contiguous, non-overlapping, and cover the complete
  requested interval.

## Output contract

The planner emits:

- The canonical UTC interval and epoch-millisecond boundaries.
- The UTC calendar-day partitioning strategy and key template.
- Each partition key, date, clipped interval, epoch-millisecond boundaries,
  duration, and interval semantics.
- An explicit `business_date_approved=false` marker.
- `execution_authorized=false` and `execution_enabled=false`.
- Zero Kafka consumption, zero offset modification, zero object publication,
  and no pipeline execution.

The output contract is defined by
`schemas/event-date-partition-selection.schema.json`.

## Command-line usage

Example command:

    python scripts/readiness/plan-event-date-partitions.py \
      --start-utc 2027-01-01T22:30:00Z \
      --end-utc 2027-01-03T02:15:00Z

The example selects three technical date partitions:

| Partition key | Inclusive start | Exclusive end |
|---|---|---|
| `event_date=2027-01-01` | `2027-01-01T22:30:00Z` | `2027-01-02T00:00:00Z` |
| `event_date=2027-01-02` | `2027-01-02T00:00:00Z` | `2027-01-03T00:00:00Z` |
| `event_date=2027-01-03` | `2027-01-03T00:00:00Z` | `2027-01-03T02:15:00Z` |

## Safety and execution boundary

This is a pure offline planning component.

It does not:

- Connect to Kafka or inspect Kafka metadata.
- Consume or publish Kafka records.
- Modify consumer-group offsets.
- Create or modify topics.
- Write to object storage.
- Start Airflow or execute a DAG.
- Authorize a pipeline run.
- Establish source completeness or a source watermark.
- Determine a banking business date.

A future interval-aware consumer and publication workflow must implement
separate execution, approval, idempotency, manifest, reconciliation, and
readiness controls. Stage 23.3 does not satisfy or bypass those requirements.
