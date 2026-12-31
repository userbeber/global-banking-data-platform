# 02 — Test Levels and Current Coverage

| Test category | Current Stage 19 evidence | Execution lane |
|---|---|---|
| Unit | Payment schema helper, DuckDB transformations, settings and source keys | Fast PR |
| Contract/schema | Valid v1/v2 fixtures, invalid payloads, compatible and breaking schema comparison | Fast PR |
| Data quality | Required values, currency format, non-negative amount, unique event IDs | Fast PR |
| Reconciliation | Per-currency event count and exact minor-unit totals against golden expectations | Fast PR |
| Security | Secret redaction in object repr, `.env` ignore rule, artifact path safety | Fast PR |
| Regression | Golden payment outputs and existing Stage 12/16/17/18 test suite | Fast PR |
| Resilience | Stable source-coordinate keys and fail-closed invalid transformation cases | Fast PR |
| Integration | Real Docker-backed Kafka/S3-compatible flow | Optional local lane |
| End-to-end | Existing bounded Stage 16 demo | Optional local lane |
| Performance/scalability | DuckDB local benchmark on synthetic rows | Optional benchmark lane |
| UAT | CSV test-case template; no approval assumed | Business review |
| Backup/DR | Existing design docs only; destructive recovery tests not part of Stage 19 | Future operational stage |

## Current limitations

The implementation in this repository is not yet a distributed Spark/Airflow/cloud deployment. The local tests cannot prove a 100-million-transactions-per-day target, multi-region availability, regulatory compliance, or production recovery objectives. Those require a production-like environment, agreed workloads, approved thresholds and accountable sign-off.
