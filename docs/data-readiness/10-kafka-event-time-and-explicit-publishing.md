# 10 — Kafka event time and explicit synthetic publishing

## Purpose

Stage 23.2.1 separates event time from Kafka record time and processing time. The existing Stage 16 topic and consumer group remain unchanged. The isolated Stage 23 topic is:

- Topic: `global-banking.payment.events.stage23.v1`
- Consumer group: `global-banking-stage23-payment-interval-pipeline`
- Required topic timestamp type: `CreateTime`
- Event-time field: `occurred_at`
- Event-time timezone: UTC
- Kafka record timestamp precision: milliseconds

The Stage 23 stream uses the existing Stage 12 `payment-event-v1` contract. This is a development stream, not a new payment schema version.

## Time definitions

- **Event time:** the business occurrence instant in the event payload's `occurred_at` field.
- **Kafka record time:** the timestamp stored in the Kafka record header/metadata.
- **Processing time:** the time the consumer or pipeline handles the record.

A Kafka `CreateTime` topic uses the timestamp supplied by the producer. The Stage 16 publisher previously omitted the explicit producer timestamp; its historical record timestamps must not be assumed to equal the payload's `occurred_at` values.

The Stage 23 publisher explicitly converts `occurred_at` to Unix epoch milliseconds and supplies it as the producer `timestamp` argument. The conversion rejects naive timestamps, non-UTC offsets, pre-epoch times and sub-millisecond precision. It does not silently truncate timestamps.

## Synthetic-only guardrails

`scripts/readiness/publish-stage23-event.py` accepts fixtures only from `data/contracts/examples/` or `data/testing/`, validates the Stage 12 schema, requires `source_system=payment-simulator`, and requires the `evt-`, `pay-` and `cust-` synthetic identifier prefixes. It targets only the Stage 23 topic and refuses to create topics.

The command requires exactly one of `--dry-run` or `--confirm-publish`. Dry run performs no Kafka network operation. Publishing is a write operation and is not part of installation or unit testing. Kafka producer idempotence protects retries within a producer session; it does not provide cross-invocation business-level deduplication. Repeated manual publication of the same fixture can create another Kafka record and must be treated as a deliberate test action.

## Topic creation

The optional `create-stage23-topic.sh --confirm-create` command creates only the dedicated Stage 23 topic with one partition and one replica if it does not already exist. It does not alter Stage 16 topic settings or publish events. Do not run it during package installation. Before publishing, inspect and confirm `message.timestamp.type=CreateTime`.

## Safety boundary

No actual publisher call is made by tests, dry runs, readiness evaluation or interval planning. No consumer subscription or record poll occurs in this increment. No offset is stored or committed. Airflow DAGs remain paused and execution authorization remains false.
