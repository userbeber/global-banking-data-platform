# 11 — Reliability, Idempotency, Replay and Failure Isolation

## 1. Failure classes

- Transient platform failure: network interruption, temporary service unavailability, worker restart.
- Source failure: unavailable extract, incomplete file, expired CDC log position, producer outage.
- Contract/data failure: invalid schema, missing key, unsupported version, invalid code or semantic violation.
- Business-control failure: count/amount mismatch, unbalanced journal, missing required reference or prohibited late arrival.
- Consumer failure: downstream endpoint unavailable, access revoked or consumer schema incompatibility.

Classify each failure and route it differently. Do not use infinite retries for deterministic data or business-control failures.

## 2. Idempotency design

- Define a stable event or record identity per source contract.
- Record processed identity and source position/watermark at the correct transactional boundary.
- Make writes deterministic for a given input and transformation version.
- Use merge/upsert or append-plus-dedup semantics appropriate to the table and event type.
- Persist run/checkpoint metadata with outputs so that restart does not skip or double-apply work.
- For financial effects, reconcile source and output control totals; do not rely only on dedupe counts.

For the Stage 12 payment event, use the contract-defined `event_id` as an event identifier. Add a source namespace to the key only where the agreed producer contract requires it and guarantees uniqueness only within that namespace.

## 3. Replay and reprocessing

Replay must specify source range/offset, schema version, target table snapshot, transformation code version and reason. Replay into a controlled run/version, compare outputs, then publish through an approved correction path. Keep original evidence and prior certified outputs auditable. Do not simply truncate a production table to retry a failed run.

## 4. Checkpoint and retention alignment

Stream replay retention must exceed the maximum supported outage/recovery window in Stage 7. If an outage exceeds source retention, use a documented source re-extract/backfill or recovery procedure. Checkpoint state is operational metadata and must be protected and recoverable.

## 5. Quarantine and dead-letter handling

Store raw rejected payload or secure reference, reason code, schema version, source identity, first-seen time and processing run. Restrict access, apply retention/deletion policy, monitor age and volume, and require a controlled correction/replay approval. Sensitive values must not appear in ordinary application logs or alert messages.
