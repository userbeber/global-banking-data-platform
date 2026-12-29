# 17 — Acceptance and Migration Roadmap

## Stage 11 acceptance

- Architecture comparison covers lake, warehouse and lakehouse.
- ADR selects a target and records alternatives/consequences.
- AWS target and local learning implementation are distinguished.
- Bronze/Silver/Gold, catalog, file format, partitioning, compaction, security, query and DR decisions are documented.
- Local DuckDB/Parquet proof of concept runs reproducibly and validates expected counts.
- Documentation explicitly states that Parquet-only output is not an Iceberg implementation.

## Migration sequence

1. Establish S3 bucket/account/network/security baselines in a non-production environment.
2. Configure Glue Data Catalog and selected Iceberg runtime versions.
3. Create a representative non-sensitive Iceberg table in a development account.
4. Test append, merge/update, delete where approved, snapshot read, schema evolution and partition evolution.
5. Test concurrent writers, commit conflict retry, job failure and recovery.
6. Test Athena and Spark read/write compatibility against the same table.
7. Benchmark table layout and maintenance using representative volume.
8. Onboard one low-risk reference or payment-derived synthetic product.
9. Complete security, residency, retention and operational approvals before any real data.
10. Promote through Test, QA, Staging and Production only after evidence and sign-off.

## Exit evidence

Keep test results, runtime versions, catalog settings, table properties, query plans, screenshots/logs, cost reports, access decisions and ADR updates in the repository. A planned AWS architecture is not deployment evidence.
