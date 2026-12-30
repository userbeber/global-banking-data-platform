# 08 — Bronze, Silver and Gold Transformation Rules

## Bronze — source evidence

- Persist source payload or source-faithful representation with ingestion metadata.
- Keep raw event/file immutable for the approved retention period.
- Store schema identifier/version, ingestion timestamp, source identity and replay coordinates when available.
- Partition and lifecycle policies must balance queryability, replay and cost; do not partition by high-cardinality personal identifiers.
- Restrict access more tightly than curated data because raw payloads can contain excess sensitive attributes.

## Silver — trusted conformed data

- Enforce schema and semantic validation; preserve rejected records and reason codes.
- Normalize timestamps to a documented standard (UTC for platform event time) while retaining source timezone/offset where relevant.
- Normalize currency, country, channel, payment status and product codes via governed references; preserve raw source code.
- Deduplicate using stable identifiers and producer sequence/event time rules.
- Model slowly changing dimensions where historical truth matters; use effective start/end and current-row controls consistent with Stage 10 models.
- Separate business event facts from current-state snapshots.
- Carry data-quality status and lineage to downstream product tables.

## Gold — consumer-oriented data products

- Build at a declared grain with explicit primary/business keys.
- Publish only fields justified by a consumer use case and approved classification.
- Include refresh/as-of time, version and quality/certification status.
- Keep aggregates reproducible from Silver and versioned transformation logic.
- Do not mix currencies without approved FX conversion; do not conflate payment initiation, authorization, settlement and ledger posting states.
- Regulatory datasets must be mapped to the relevant jurisdictional definitions and approved reporting calendar.

## Local proof-of-concept boundary

Stage 11's DuckDB + Parquet build demonstrates a small Bronze/Silver/Gold file flow. It is suitable for validating deterministic transformations and local tests. It is not a transactional Iceberg table implementation, distributed Spark pipeline, CDC service, Kafka stream or production data catalogue.
