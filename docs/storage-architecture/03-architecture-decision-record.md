# 03 — Architecture Decision Record: Lakehouse Selection

- **ADR:** 0012
- **Status:** Accepted as target architecture; local Parquet proof of concept is not Iceberg certification.
- **Decision owner:** Enterprise Data Architecture Board
- **Date:** 2026-12-29

## Context

The platform must support multi-domain banking analytics, CDC, streaming, batch, regulatory evidence, historical reconstruction, financial controls and ML. It must be AWS-compatible, locally learnable, cost-aware and based on interoperable formats where practical.

## Decision

1. Select a lakehouse for the analytical platform.
2. Use Amazon S3 for AWS object storage.
3. Use Apache Iceberg as the open table format for curated Bronze/Silver/Gold analytical tables, subject to table-specific mutability and retention policy.
4. Use Parquet as the columnar data file format for tabular data.
5. Use AWS Glue Data Catalog as the initial AWS catalog integration.
6. Use AWS Glue Spark or EMR Spark for distributed transformation; evaluate engine/catalog compatibility before production selection.
7. Use Athena for initial serverless exploration and SQL access; evaluate Redshift for workloads whose concurrency, semantic-serving or isolation requirements demand it.
8. Use DuckDB + Parquet for the lightweight local Stage 11 proof of concept. This is a file-based medallion demonstration, not an Iceberg table implementation.

## Why

The design needs a shared open storage layer with table-level metadata, schema evolution, partition evolution, snapshots and support across multiple analytical engines. Apache Iceberg is designed as an open table format for large analytic datasets and documents schema/partition evolution and snapshot-based table state. See the official Iceberg documentation linked below.

## Alternatives considered

- Plain object-store data lake with Parquet folders: rejected as the only curated-table design because file paths and file naming do not provide table transaction semantics by themselves.
- Warehouse-only: rejected as the only analytical storage foundation; may be used selectively for serving.
- Delta Lake or Apache Hudi: viable alternatives; not selected for this reference portfolio to keep one target table format and reduce interoperability branches.

## Consequences

### Positive

- Shared analytical foundation for BI, data science, risk and regulatory datasets.
- Open Parquet data files and Iceberg table metadata.
- Snapshot-based reproducibility and controlled table evolution when supported by the chosen engine/catalog.
- Storage and compute can be scaled separately.

### Negative / obligations

- Must operate catalog permissions, metadata, snapshots, compaction, orphan-file cleanup and retention.
- Must test writer/reader compatibility and concurrency for each selected engine version.
- Must manage small files and partition design.
- Must not replicate restricted data across regions without an approved legal and privacy basis.
- Must not claim Iceberg semantics based solely on reading/writing Parquet files.

## Revisit triggers

Revisit if engine interoperability is inadequate, operational overhead exceeds value, query concurrency requires a dedicated warehouse, table maintenance becomes a bottleneck, or regulatory/data residency requirements change.

## References

- Apache Iceberg introduction: https://iceberg.apache.org/docs/latest/
- Apache Iceberg evolution: https://iceberg.apache.org/docs/latest/evolution/
- Apache Iceberg specification: https://iceberg.apache.org/spec/
- AWS Glue Iceberg guidance: https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-format-iceberg.html
