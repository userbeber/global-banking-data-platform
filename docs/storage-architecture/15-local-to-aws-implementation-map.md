# 15 — Local-to-AWS Implementation Map

| Concern | Local learning implementation | AWS target | Evidence boundary |
|---|---|---|---|
| SQL operational source | Existing PostgreSQL 16 container | Managed source database / banking systems | PostgreSQL is a synthetic source, not a core banking product |
| Raw/curated file proof | DuckDB + Parquet + local filesystem | S3 + Iceberg | Local PoC does not implement Iceberg metadata |
| Transformation | DuckDB SQL for small proof; Spark local mode later | Glue Spark / EMR Spark | Local row counts are not scale evidence |
| Catalog | File manifest/report in PoC | Glue Data Catalog | Local manifest is not a catalog service |
| Query | DuckDB SQL | Athena / optional Redshift | Query latency is environment-specific |
| Streaming | Kafka in later implementation phase | MSK or approved service | Not part of the Stage 11 Parquet PoC |
| Orchestration | Bash for one-shot PoC; Airflow later | MWAA or approved scheduler | Do not claim an Airflow DAG exists unless implemented |
| Identity/secrets | Local synthetic-only credentials | IAM, KMS, Secrets Manager | No AWS security deployment is implied |

## Hardware guardrail

The user's WSL environment exposes roughly 7.8 GiB RAM. Keep the Stage 11 proof of concept small and single-process. Do not start Kafka, Spark, Airflow, PostgreSQL and MinIO all at once. Later stages will define profiles and resource budgets for groups of services.
