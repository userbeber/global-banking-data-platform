# 10 — Schema Evolution, Partition Evolution and Snapshots

## Schema evolution

Use backward-compatible changes by default: add nullable fields with defined semantics, publish a new contract version, backfill only when required and coordinate consumers. Renames, drops and type narrowing require impact assessment and migration plan. Iceberg supports several in-place schema evolution operations, but engine/catalog behavior must be tested for the selected release.

## Partition evolution

Use table metadata to evolve a partition specification when query patterns or volume change. Avoid consumers depending on raw directory paths; query through the table/catalog abstraction.

## Snapshot policy

- Retain snapshots according to recovery, audit and regulatory needs.
- Use tags/branches or equivalent controls for long-running reproducible reports where supported.
- Define snapshot expiration and orphan-file cleanup together; do not clean files before confirming retention and references.
- Keep a recovery point or export for critical tables according to the approved RPO.

## Report reproducibility

For every controlled financial or regulatory report, capture table snapshot IDs or an equivalent immutable input reference, code version, parameter set, FX rate set, reporting date, run ID and approval record.
