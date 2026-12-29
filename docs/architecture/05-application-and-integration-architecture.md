# 05 — Application and Integration Architecture

## 1. Integration patterns

| Pattern | Appropriate use | Key controls |
|---|---|---|
| CDC | High-change relational sources where log-based capture is approved | Source impact limits, offsets, schema changes, delete semantics, snapshot coordination. |
| Event streaming | Payment lifecycle, fraud signal and status events | Schema registry, key strategy, replay, idempotency, ordering scope, DLQ. |
| REST API | CRM, FX and partner/reference services | OAuth/mTLS where available, pagination, rate limits, retries, timeout and idempotency. |
| Batch file | GL close, regulatory extracts and controlled snapshots | File manifest, checksum, encryption, atomic arrival, control totals and late-file policy. |
| Snapshot | Initial load, periodic reconciliation and sources without CDC | Consistent snapshot timestamp, watermark, change overlap and deduplication. |

## 2. Event backbone

Use Apache Kafka in the open-source local profile and Amazon MSK as the AWS managed target. Topic boundaries follow domain events, not every source table. Example topic families:

- `payments.lifecycle.v1`
- `fraud.alerts.v1`
- `aml.monitoring-signals.v1` (restricted)
- `customer.profile-changes.v1` (tokenized identifiers where possible)
- `reference.fx-rates.v1`

Topic names are examples. Actual naming, retention and ACLs are governed by the event catalog.

## 3. Event envelope

Every event should carry a stable event ID, event type, schema version, producer, source entity key/token, event timestamp, publication timestamp, correlation ID, causation ID, region/jurisdiction and payload. Avoid placing unnecessary direct identifiers in headers or payloads.

## 4. Delivery and ordering semantics

Assume at-least-once delivery across distributed boundaries. Consumers must be idempotent. Ordering is guaranteed only within a defined partition key, such as payment ID, not globally across all events. Late and out-of-order events require event-time handling and correction policy.

## 5. API integration standards

- Contract-first OpenAPI specifications.
- Explicit authentication and authorization scopes.
- Pagination and filtering limits.
- Request IDs and end-to-end correlation IDs.
- Bounded retries with exponential backoff and jitter.
- Circuit breakers or equivalent dependency protection.
- Idempotency keys for retriable writes (the platform's normal source integration should be read-only).
- PII minimization and response-field allowlists.
- Version/deprecation policy and consumer notification.

## 6. Orchestration

Use Apache Airflow for data workflow scheduling and dependency management. Do not use Airflow as a high-throughput event bus or as a replacement for a streaming processor. Streaming consumers operate continuously or in bounded jobs; Airflow coordinates batch, backfills, reconciliation and periodic product publication.

## 7. Failure handling

Classify transient, permanent, contract, quality, security and business-rule failures. Retry only safe transient errors. Quarantine invalid data with reason codes and restricted access. Dead-letter queues need replay controls, ownership, retention and evidence. Backfills must be idempotent and approved for source capacity and downstream impact.

## 8. Integration test boundary

Tests must cover schema compatibility, duplicate delivery, out-of-order events, late arrivals, missing source fields, API throttling, CDC snapshot handoff, file corruption, partial batches, consumer restart and replay.
