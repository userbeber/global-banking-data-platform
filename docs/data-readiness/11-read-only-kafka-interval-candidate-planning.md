# 11 — Read-only Kafka interval candidate planning

## Purpose

`scripts/readiness/plan-kafka-interval.py` inspects the Stage 23 topic for a requested UTC interval `[start_utc, end_utc)`. It collects topic partition IDs, `message.timestamp.type`, low/high watermarks, consumer-group committed next offsets, and Kafka `offsets_for_times` lookup results for both interval boundaries.

## Read-only behavior

The planner calls `AdminClient.describe_topics` and `describe_configs`, plus `get_watermark_offsets`, `committed` and `offsets_for_times`. It deliberately does not use `Consumer.list_topics` because that API can trigger topic auto-creation when broker auto-create is enabled. It does not call `subscribe`, `assign`, `poll`, `seek`, `store_offsets` or `commit`. Auto-commit and auto-offset-store are disabled, and topic auto-creation is disabled. The planner never creates or modifies a topic.

The planner is allowlisted to `global-banking.payment.events.stage23.v1`; it cannot inspect the existing Stage 16 stream accidentally. The separate Stage 23 consumer-group ID is used only to read committed-offset metadata.

## Candidate-only semantics — critical

The offsets returned by `offsets_for_times` are lower-bound candidates based on Kafka record timestamps. They are **not** proof that every record in the range has payload `occurred_at` in the requested interval. Producer timestamps can be out of order, so a late record at a later offset can carry an earlier event time. A timestamp index lookup cannot by itself guarantee that such late events are included.

For that reason the command emits `decision=CANDIDATES_ONLY`, `execution_authorized=false`, `source_watermark_established=false`, and warnings that require payload-level event-time filtering and an independent source-watermark contract. If topic timestamp type is not `CreateTime`, partition coverage is inconsistent, watermarks are invalid or candidate offsets are outside retention, the plan is `BLOCKED`.

The candidate range may be used to guide a subsequent investigation, but it must not be passed to a consuming pipeline as an exact interval until Stage 23 implements and tests a record-level selection strategy, allowed-lateness watermark, retention coverage and late-arrival handling.

## Example

```bash
python scripts/readiness/plan-kafka-interval.py \
  --start-utc 2027-01-01T00:00:00Z \
  --end-utc 2027-01-01T01:00:00Z
```

A missing topic is an expected diagnostic until the dedicated topic has been deliberately created. The planner does not auto-create it.
