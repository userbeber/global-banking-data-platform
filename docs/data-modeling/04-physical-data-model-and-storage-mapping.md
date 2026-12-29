# 04 — Physical Data Model and Storage Mapping

## Local operational reference

The local reference implementation uses PostgreSQL 16-compatible DDL under `sql/ddl/`. Schemas separate reference data (`ref`), canonical operational entities (`core`), financial-crime intelligence (`risk`), lending (`credit`), accounting (`finance`) and analytics (`analytics`).

## PostgreSQL physical conventions

- `uuid` identifiers use `gen_random_uuid()` defaults for locally generated surrogate keys.
- Timestamps representing events or system observations use `timestamptz` and UTC semantics.
- Financial amounts use fixed-precision `numeric`, not binary floating-point.
- Currency is stored as a three-character code and is never inferred from a country.
- Source keys are stored with source-system identity.
- Tokenized account or identity references are used; real account numbers, card data and identity documents are out of scope.
- JSONB is reserved for bounded source-event payload evidence, not used as a replacement for governed columns.

## AWS lakehouse target mapping

| Layer | AWS reference | File/table format | Responsibility |
|---|---|---|---|
| Bronze | S3 landing prefixes | Parquet or immutable source objects; Iceberg where table semantics are needed | Preserve source evidence, source metadata and ingestion context |
| Silver | S3 + Glue Catalog | Apache Iceberg tables over Parquet | Validated, deduplicated, standardized canonical entities and events |
| Gold | S3 + Glue Catalog; optional Redshift serving | Iceberg/Parquet or warehouse tables | Product-specific dimensional, aggregate and regulatory-ready models |
| Catalog | Glue Data Catalog | Table metadata | Discoverability, schema metadata and integration with governance |
| Query | Athena / optional Redshift | SQL | Governed query and serving patterns |

## Production design considerations

Partitioning and clustering must follow query patterns and data retention. Avoid high-cardinality partition keys such as customer ID. Candidate partitioning dimensions may include business date and region, with file sizing and compaction monitored. The correct design must be demonstrated with representative query and ingestion benchmarks.

The local PostgreSQL schema demonstrates relational integrity and canonical semantics. It does not prove S3/Iceberg scale, AWS availability or production performance.
