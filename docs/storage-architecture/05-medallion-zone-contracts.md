# 05 — Bronze, Silver and Gold Storage Design

| Layer | Purpose | Mutation policy | Typical data | Gate before promotion |
|---|---|---|---|---|
| Bronze | Preserve source evidence | Append/immutable by ingestion batch; corrections create new evidence/version | CDC envelopes, API responses, source extracts | Transport integrity, checksum, source identity, schema/version capture |
| Silver | Canonical, valid and conformed domain records | Controlled merge/upsert with history and replay-safe keys | Customer, account, payment, event, ledger, FX | Type validation, deduplication, referential integrity, currency/time rules, privacy policy |
| Gold | Consumer-ready data products and aggregates | Product-owned refresh or snapshot with documented correction policy | Customer 360, payment KPIs, fraud features, finance marts | Product acceptance, reconciliation, freshness, lineage and owner approval |

## Required metadata

Every ingested record or file should be traceable to source system, source object/table/topic, source primary key/event ID, source event time, ingestion time, batch/run ID, schema version, extraction method and checksum or equivalent integrity evidence.

## Replay and correction

Bronze evidence must support replay subject to legal retention, erasure and privacy requirements. Reprocessing must be idempotent. Silver corrections must preserve required history and record the reason, actor/process and effective time. Gold outputs must be reproducible from identified upstream snapshots and code versions where the use case requires auditability.

## Anti-patterns

- Treating Bronze as an uncontrolled dumping ground.
- Applying irreversible business logic during ingestion.
- Publishing Gold outputs without owner, grain, definition and freshness contract.
- Copying full PII into every layer without purpose or retention review.
