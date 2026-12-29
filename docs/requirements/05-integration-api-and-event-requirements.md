# 05 — Integration, API and event requirements

## 1. Integration patterns

The simulated bank uses multiple source patterns: relational extracts, CSV/object files, REST APIs, event streams and CDC-like change feeds. A source adapter must document protocol, authentication mode, source owner, schema, extraction window, rate/volume expectations, watermark semantics, retry behavior and support contact.

## 2. Integration requirements

| ID | Priority | Requirement | Verification |
|---|---|---|---|
| IR-001 | Must | Each source adapter shall have a registered source ID, owner, interface type, classification, schema/contract version and operational contact. | Source registry completeness test. |
| IR-002 | Must | Batch extraction shall record source snapshot or extraction watermark, start/end time, run ID and record counts. | Batch metadata test. |
| IR-003 | Must | API clients shall use configured timeouts, bounded retries with backoff and explicit handling for rate limits and non-retriable responses. | Mock API fault tests. |
| IR-004 | Must | Event consumers shall tolerate duplicate and out-of-order delivery using event ID, event time and documented ordering key. | Duplicate and disorder test. |
| IR-005 | Must | CDC processing shall preserve operation type, source transaction/LSN or equivalent cursor where available, and delete/tombstone semantics. | CDC insert/update/delete test. |
| IR-006 | Must | Each published API shall define authentication, authorization, request/response schema, error model, pagination, rate limit, version and deprecation policy. | API contract tests. |
| IR-007 | Must | Each event topic/stream shall define key, schema, partitioning rationale, retention, delivery semantics and consumer expectations. | Event contract review. |
| IR-008 | Must | Schema compatibility shall be checked in CI before a producer change is merged. | CI compatibility test. |
| IR-009 | Should | Failed messages shall be sent to a controlled dead-letter/quarantine path with original metadata and failure reason. | Poison-message test. |
| IR-010 | Must | Reprocessing shall use an explicit replay range and idempotency key and shall not accidentally trigger external side effects. | Replay and negative side-effect test. |

## 3. Delivery semantics

The design must not claim end-to-end exactly-once processing merely because a broker or framework has an exactly-once feature. State the actual guarantee at each boundary. The default contract is at-least-once delivery with idempotent processing and deduplication for the local demonstration unless a stronger end-to-end proof is documented.

## 4. Canonical event envelope

A synthetic event should include at least:

- `event_id`: globally unique event identifier within the simulated platform.
- `event_type`: governed event name.
- `event_version`: contract version.
- `source_system`: source namespace.
- `entity_id`: business entity identifier.
- `event_time`: source event timestamp in UTC.
- `ingested_at`: platform ingestion timestamp in UTC.
- `correlation_id`: end-to-end trace identifier.
- `schema_version`: payload schema version.
- `payload`: business attributes governed by the event contract.

Sensitive fields must not be added to the envelope by convenience. Event payloads use synthetic identifiers and approved field lists.

## 5. API behavior

- Use explicit resource names and stable product interfaces.
- Return documented HTTP status codes and machine-readable error codes.
- Do not expose stack traces, secrets or restricted attributes in error responses.
- Support pagination and deterministic ordering for list operations.
- Include request/correlation IDs for operational traceability.
- Treat breaking changes as a new major contract version or follow an approved compatibility strategy.

## 6. Source failure behavior

A source outage must not be disguised as an empty successful extract. The adapter records source status, last successful watermark, outage window and retry state. A dependent product must publish a stale/degraded status or block publication according to its criticality and product contract.

## 7. Local implementation note

For local tests, use small synthetic data and contract fixtures. Mock unavailable bank source systems; never connect to real banking systems. Kafka/event technology and API frameworks are implementation choices to be confirmed by the architecture stage. Contract semantics must remain portable if the runtime changes.
