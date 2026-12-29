# Stage 11 Acceptance Criteria

- [ ] Lake, warehouse and lakehouse options are compared against banking workloads and controls.
- [ ] ADR-0012 records the selected lakehouse architecture and alternatives.
- [ ] Amazon S3, Iceberg, Parquet and Glue Catalog responsibilities are clear.
- [ ] AWS target architecture is separated from local implementation evidence.
- [ ] Bronze, Silver and Gold zone semantics and promotion gates are documented.
- [ ] Partitioning, file sizing, compaction, snapshots, lifecycle and schema evolution are addressed.
- [ ] Query/serving patterns and optional warehouse decision criteria are documented.
- [ ] Security, privacy, residency, audit and DR controls are addressed.
- [ ] Local DuckDB/Parquet proof of concept runs and creates Bronze, Silver and Gold Parquet files.
- [ ] Proof of concept asserts expected row counts and quality conditions.
- [ ] Documentation clearly states that the local Parquet proof is not an Iceberg implementation.
- [ ] No generated outputs or secrets are staged for GitHub.
