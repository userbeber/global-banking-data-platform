# ADR-0010 — Enterprise Target Architecture

- **Status:** Accepted as the portfolio target baseline; subject to change as implementation evidence emerges.
- **Date:** 2026-12-29
- **Decision owners:** Enterprise Architecture Review Board (fictional), Data Platform Architect, Security Architecture, domain product owners.

## Context

Stages 1–8 established business goals, KPIs, accountable stakeholders, seven data products, business value, requirements, reliability objectives and nine assessed source categories. The platform needs a coherent architecture that supports batch and streaming workloads, governed lakehouse storage, analytics, ML, security, regional controls and disaster recovery. The developer environment is local-first and does not require AWS spend; WSL currently exposes approximately 7.8 GiB memory.

## Decision

Adopt a layered, domain-oriented lakehouse architecture with:

- Kafka-compatible event ingestion for event-driven sources and controlled CDC integration.
- API and batch ingestion for sources not suitable for streaming.
- S3 object storage, Parquet and Apache Iceberg as the AWS target data foundation.
- Bronze, Silver and Gold logical zones with a separate restricted-data boundary.
- Glue Data Catalog/Athena as the AWS metadata and query baseline; Redshift optional for demonstrated warehouse needs.
- Spark for larger transformations, SQL/dbt for governed analytical transformations, and Airflow for batch/backfill orchestration.
- Federated domain data-product ownership with central platform/security/governance guardrails.
- AWS multi-account/VPC target with private workload subnets, IAM, KMS, Secrets Manager, audit and monitoring controls.
- Local Docker Compose/open-source implementation using synthetic data, enabled incrementally to fit workstation limits.
- ECS/Fargate or managed services as baseline compute; EKS optional only where justified.

## Alternatives considered

1. Warehouse-only: simpler BI serving but less natural for replayable raw events and diverse data products.
2. Lake-only without table/catalog governance: cheaper to start but weaker transactional table management, schema evolution and product governance.
3. Fully serverless AWS-only: lower infrastructure operations but weak local parity and potential provider-specific coupling.
4. Kubernetes-first: portable orchestration but adds significant operational and memory burden without a proven requirement.
5. Kafka for every integration: consistent event backbone but unsuitable or unnecessarily expensive for all source systems; batch/API/CDC remain valid patterns.

## Consequences

### Positive
- Supports mixed batch and streaming patterns.
- Separates operational systems from analytical consumers.
- Preserves raw evidence and enables replay/reprocessing.
- Establishes clear product ownership and metadata controls.
- Provides a credible AWS path while remaining locally executable.

### Negative / trade-offs
- More platform components and operational skills are required.
- Kafka, Spark and Airflow are resource intensive locally.
- AWS managed components can be expensive if enabled without workload justification.
- Cross-region data governance and identity resolution are complex.
- Local service substitutes do not perfectly reproduce AWS semantics.

## Guardrails

- No real banking data in the public portfolio.
- No AWS resource creation without explicit budget approval and teardown plan.
- No production performance or availability claims without representative evidence.
- No direct PII in broad event topics when tokenized IDs suffice.
- No exactly-once end-to-end claim; document delivery semantics and idempotency.
- No EKS/MWAA/MSK/Redshift deployment solely for appearance.

## Review triggers

Revisit this ADR when measured workloads contradict the selected patterns, regional residency rules change, a source cannot support the assumed integration, costs exceed approved targets, managed service capability changes, or architecture testing identifies a material security/reliability gap.
