# 06 — File Formats and Open Table Formats

## Decision

- **Parquet:** primary columnar file format for structured analytical table data.
- **Apache Iceberg:** table format and metadata layer for curated analytical tables.
- **JSON/Avro/Protobuf:** suitable source/event interchange formats where source contracts require them; not the default long-term analytical storage format.
- **CSV:** acceptable for small controlled reference extracts or fixtures; not preferred for large curated analytics.

## Important distinction

Parquet is a columnar file format. It does not, by itself, provide multi-file atomic commits, table snapshots, row-level delete semantics, schema/partition evolution governance or a catalog. Iceberg tracks data files and table metadata/snapshots; the chosen catalog and compute engine must be configured and tested to provide the expected operational behavior.

## Why Iceberg

Iceberg documents schema changes such as add, drop, rename and type widening, as well as partition evolution. Its table metadata tracks schemas, partitioning and snapshots. Engine support and feature compatibility must still be validated for the specific versions deployed.

## Format controls

- Use explicit decimal types for money; do not store monetary values as floating-point.
- Store timestamps with a documented timezone convention (normally UTC instants plus business timezone attributes where needed).
- Preserve source currency and amount separately from converted reporting values.
- Use compression and row-group settings based on measured workload.
- Do not publish private customer fields in open/public test fixtures.
