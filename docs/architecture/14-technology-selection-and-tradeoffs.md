# 14 — Technology Selection and Trade-offs

## 1. Selected stack

| Capability | Selected technology | Why selected | Trade-off / alternative |
|---|---|---|---|
| Language | Python | Broad data, API, testing and ML ecosystem | Runtime/version compatibility must be pinned. |
| Query/transformation | SQL + dbt | Testable, modular analytics models | dbt adapter and engine compatibility must be verified. |
| Batch compute | Apache Spark | Distributed processing pattern and broad ecosystem | Heavy locally; use local mode and bounded data. |
| Streaming | Apache Kafka | Demonstrates event backbone and ecosystem | Operationally heavy; compare managed Kinesis in AWS. |
| Orchestration | Apache Airflow | DAG-based dependency and backfill management | Resource overhead; not a streaming runtime. |
| Storage | S3 + Parquet + Iceberg | Durable object storage and open table format | Table maintenance/catalog compatibility requires testing. |
| Catalog | Glue Data Catalog in AWS | AWS integration and metadata management | Local metastore differs. |
| IaC | Terraform | Declarative, reviewable cloud resources | State security, module testing and drift control are essential. |
| Containers | Docker Compose | Reproducible local service profile | Not a production cluster or HA platform. |
| CI/CD | GitHub Actions | Repository-native automation | Runner secrets and OIDC trust need care. |
| Analytics | Athena; optional Redshift | Serverless lake queries plus warehouse option | Redshift has cost/operations implications. |
| ML | SageMaker target; local scikit-learn | Managed lifecycle plus low-cost learning | Local model is not equivalent to managed production operations. |
| Runtime platform | ECS/Fargate baseline; EKS optional | Reduces Kubernetes operational burden | EKS retained where portability/control justifies complexity. |

## 2. Alternatives considered

### MSK vs Kinesis

MSK aligns with Kafka client compatibility and the selected open-source Kafka learning path. Kinesis may be simpler and more AWS-native for AWS-only ingestion. Choose after evaluating ordering, retention, throughput, ecosystem, support model and cost.

### Glue vs EMR Serverless

Glue provides integrated ETL/catalog features. EMR Serverless may suit more general Spark workloads and dependency control. Benchmark representative jobs and compare operational requirements.

### MWAA vs alternative orchestration

MWAA is useful when Airflow DAG portability and managed Airflow operations matter. It has a meaningful baseline cost. Do not deploy MWAA for a small portfolio workload without a justified need.

### Redshift vs Athena

Athena fits ad hoc and lake query workloads. Redshift fits defined warehouse workloads requiring concurrency and performance management. A hybrid is possible but adds duplicated storage/serving cost and data movement.

## 3. Local hardware guardrail

Use an incremental Compose profile. Do not run all services simultaneously on the observed 7.8 GiB WSL memory profile. Keep EKS, MWAA, MSK, Redshift and SageMaker in the AWS reference architecture until a separate approved deployment budget exists.

## 4. Decision method

Score candidate technologies against functional fit, security, reliability, operability, skill ecosystem, interoperability, portability, cost, local resource footprint, licensing and exit strategy. Record weights and evidence in an ADR rather than selecting based on popularity.
