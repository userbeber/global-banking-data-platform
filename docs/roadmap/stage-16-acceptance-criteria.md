# Stage 16 — Acceptance Criteria

## Required outcomes

- [ ] Pinned dependencies install in the project Python 3.14 virtual environment.
- [ ] Unit tests pass for contract validation and DuckDB transformations.
- [ ] Producer validates the Stage 12 payment-event v1 schema before publication.
- [ ] Producer publishes a synthetic event to the Stage 16 Redpanda topic.
- [ ] Consumer disables auto-commit and uses bounded polling.
- [ ] Valid raw event is written to S3 Bronze with stable source topic/partition/offset key.
- [ ] Invalid message is written to S3 Quarantine before offset acknowledgement.
- [ ] Silver Parquet contains typed amount, source coordinates and pipeline metadata.
- [ ] Gold output groups totals by currency without cross-currency aggregation.
- [ ] Run manifest records counts, output keys and run ID without credentials.
- [ ] Kafka offsets are committed only after object outputs and manifest have persisted.
- [ ] Local Parquet readback and S3 object existence are verified.
- [ ] PostgreSQL schemas, tables and volume remain unchanged.
- [ ] Generated artifacts, secrets and environment files remain excluded from Git.
- [ ] At-least-once semantics and local single-broker limitations are documented.
- [ ] All diagrams and inventory agree with implementation.

## Review evidence

A reviewer should be able to trace a synthetic Stage 12 payment event from contract validation and Kafka publishing through Bronze, Silver and currency-grain Gold, inspect the S3 run manifest, and verify the consumer offset is only acknowledged after successful output persistence.

## Exit decision

Stage 16 is complete when unit and integration tests pass, the local run manifest is persisted, expected Parquet and S3 outputs are readable, PostgreSQL remains untouched, and the handoff limitations are accepted. This local implementation is not a production banking platform.
