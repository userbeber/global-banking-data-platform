# 06 — AWS Cloud and Account Architecture

## 1. AWS target pattern

Use a multi-account AWS organization with separate security/log archive, shared services, development, test/non-production and production accounts where governance and budget allow. Production data is isolated from sandbox workloads. Account vending, control policies and centralized audit are managed through an approved landing-zone pattern (for example, AWS Control Tower where adopted).

## 2. Service mapping

| Capability | AWS target | Local portfolio equivalent / approach |
|---|---|---|
| Object storage | Amazon S3 | S3-compatible local object store (for example, MinIO) |
| Table/catalog metadata | AWS Glue Data Catalog | Local catalog/metastore selected with supported engine |
| SQL query | Amazon Athena | DuckDB or Trino profile over local files |
| Stream broker | Amazon MSK | Apache Kafka single-broker development profile |
| CDC | AWS DMS or approved connector | Synthetic CDC generator / Debezium only when configured |
| Batch/ETL Spark | AWS Glue or EMR Serverless | Spark local mode / small container job |
| Orchestration | Amazon MWAA or managed orchestration alternative | Apache Airflow local profile |
| Warehouse | Amazon Redshift | PostgreSQL for small demo; not performance-equivalent |
| API compute | API Gateway + Lambda or ECS/Fargate | FastAPI container |
| ML | Amazon SageMaker | Local Python/scikit-learn experiment; optional MLflow tracking |
| Secrets | AWS Secrets Manager | Local `.env` for non-secret examples; never commit secrets |
| Encryption keys | AWS KMS | Local development key handling; no claim of KMS equivalence |
| Identity | IAM Identity Center/IAM | Local service accounts and environment-specific credentials |
| Monitoring | CloudWatch, CloudTrail, Config and security services | Prometheus/Grafana/OpenTelemetry and container logs |
| IaC | Terraform AWS provider | Terraform validate/plan; local Compose is the runnable profile |

## 3. AWS network placement

Data stores, brokers, databases, orchestration workers and internal APIs reside in private subnets. Public ingress is limited to controlled edge components such as an API Gateway/WAF entry point or approved administrative access path. Use VPC endpoints/PrivateLink where appropriate to avoid unnecessary public routing.

## 4. Storage layout

Use separate buckets or rigorously isolated prefixes/access points for landing, Bronze, Silver, Gold, restricted data, logs and backups. Apply block-public-access, encryption, versioning where justified, lifecycle policies, access logging and policy validation. Bucket/prefix design must account for regional residency and cross-account access.

## 5. Deployment compute choices

- Prefer managed services when they reduce operational burden and meet controls.
- Use Glue or EMR Serverless for Spark-style transformations depending on job/runtime requirements.
- Use MSK only where Kafka compatibility, throughput, retention or ecosystem requirements justify the cost/complexity; compare Kinesis as an AWS-native alternative.
- Use MWAA only when Airflow DAG compatibility and operating model justify its baseline cost; a lower-cost orchestrator may fit simpler workloads.
- Keep EKS optional. Use ECS/Fargate or managed serverless components for the baseline unless Kubernetes portability or platform requirements are proven.

## 6. Account and environment separation

No production data is copied into developer accounts. Test data is synthetic or formally masked. IAM boundaries prevent non-production identities from reading production datasets. CI roles use short-lived federation (OIDC) rather than long-lived access keys where supported.

## 7. Cost control

The chosen zero-AWS-spend requirement means the project is not deployed to real AWS at this stage. AWS templates are reference material. Before any real deployment, prepare a service-by-service estimate, budget alerts, quotas, teardown plan, retention controls and approval. Do not create NAT gateways, managed Kafka, MWAA, Redshift, EKS or always-on clusters merely to make a diagram look enterprise-grade.
