# 14 — AWS Reference Architecture

| Capability | AWS target | Notes |
|---|---|---|
| Object storage | Amazon S3 | Versioning, lifecycle, encryption, access logging and replication policy |
| Table format | Apache Iceberg | Parquet data files and Iceberg metadata; validate supported format version/features |
| Catalog | AWS Glue Data Catalog | Table database/metadata integration; secure catalog access |
| Governance | AWS Lake Formation + IAM | Fine-grained permissions; test cross-account and engine behavior |
| Batch/stream processing | AWS Glue Spark / Amazon EMR | Choose managed runtime based on workload and compatibility |
| CDC | AWS DMS where appropriate | Source-specific CDC feasibility, logs, permissions and latency must be assessed |
| Event streaming | Amazon MSK or approved event service | Topic retention, partitions, schema and replay controls |
| SQL query | Amazon Athena | Workgroups, scan limits, query history and access policies |
| Warehouse serving | Amazon Redshift (optional) | Add only for justified workload requirements |
| Orchestration | Amazon MWAA or managed workflow option | Avoid deploying orchestration solely for simple scheduled tasks |
| Observability | CloudWatch, CloudTrail and data quality/lineage tooling | Metrics, logs, audit and cost attribution |
| Keys/secrets | AWS KMS and Secrets Manager | Key policies, rotation, boundaries and audit |

This is a reference architecture, not deployed infrastructure. Service names, versions, feature support and regional availability must be revalidated during actual implementation. AWS documents Glue integration with Iceberg and S3-backed tables; see the links in the ADR.
