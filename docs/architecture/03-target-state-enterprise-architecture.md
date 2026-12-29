# 03 — Target-State Enterprise Architecture

## 1. Logical architecture

```mermaid
flowchart TB
  subgraph Producers[Producers]
    DB[Operational Databases]
    EVT[Payment and Risk Events]
    API[Partner and Reference APIs]
    FILE[Controlled Files]
  end
  subgraph Ingestion[Ingestion and Landing]
    CDC[CDC Connectors]
    KAFKA[Kafka / Managed Streaming]
    APIC[API Ingestion Services]
    BATCH[Batch Ingestion]
    RAW[Immutable Bronze Landing]
  end
  subgraph Lakehouse[Lakehouse Core]
    BR[Bronze: source-aligned]
    SI[Silver: standardized and validated]
    GO[Gold: domain data products]
    META[Catalog, Schema Registry, Lineage]
    DQ[Data Quality and Reconciliation]
  end
  subgraph PlatformOps[Platform Control Plane]
    AIR[Airflow Orchestration]
    CI[GitHub Actions CI/CD]
    IAC[Terraform IaC]
    OBS[Metrics, Logs, Traces and Alerts]
    SEC[IAM, KMS, Secrets and Audit]
  end
  subgraph Consumption[Consumers]
    ATH[Athena / SQL Query]
    WH[Redshift or Equivalent Warehouse]
    API2[Data Product APIs]
    DASH[BI Dashboards]
    FEAT[ML Feature and Training Data]
    REG[Regulatory Outputs]
  end
  DB --> CDC --> KAFKA
  EVT --> KAFKA
  API --> APIC
  FILE --> BATCH
  KAFKA --> RAW
  APIC --> RAW
  BATCH --> RAW
  RAW --> BR --> SI --> GO
  META --- BR
  DQ --- SI
  DQ --- GO
  AIR --> CDC
  AIR --> BR
  AIR --> SI
  AIR --> GO
  CI --> AIR
  IAC --> PlatformOps
  SEC --- Ingestion
  SEC --- Lakehouse
  OBS --- PlatformOps
  GO --> ATH
  GO --> WH
  GO --> API2
  ATH --> DASH
  WH --> DASH
  GO --> FEAT
  GO --> REG
```

## 2. Architectural planes

### Data plane
Moves and stores source data, standardized data and curated products.

### Control plane
Manages orchestration, contracts, catalog, policy, identity, deployments, quality rules and operational controls.

### Consumption plane
Exposes products through SQL, BI, APIs, file exports and ML feature/training interfaces.

### Security and observability plane
Applies identity, encryption, network policy, audit, monitoring, alerting and incident evidence across all other planes.

## 3. Primary data path

1. Source owner approves extraction and defines load limits.
2. Ingestion captures data using CDC, events, APIs or batch.
3. Landing assigns source system, source event ID, ingestion timestamp, schema version, region and batch/run ID.
4. Bronze preserves source-aligned records and ingestion evidence.
5. Silver applies parsing, standardization, deduplication, validation, reference joins and sensitive-field controls.
6. Gold publishes domain-owned data products with tested contracts and product-specific semantics.
7. Consumers access only approved products through authorized interfaces.
8. Quality, lineage, freshness, cost and operational signals are published to the control plane.

## 4. Data processing semantics

The default delivery model is at-least-once for events and replayable batch ingestion. Consumers must be idempotent using stable source event identifiers and deterministic business keys. Exactly-once end-to-end processing is not assumed; transactional guarantees are documented per boundary. Duplicate detection and reconciliation remain explicit requirements.

## 5. Lakehouse choice

Use object storage with Parquet and Apache Iceberg table semantics for the AWS target. Use a local S3-compatible object store for local demonstrations. The catalog must track database/schema/table versions, owners, classification, contract version and lineage. Do not claim the local object store is Amazon S3 or that local catalog behavior is identical to AWS Glue.

## 6. Serving patterns

- Athena: exploratory SQL and governed lakehouse queries in AWS target.
- Redshift: optional high-concurrency warehouse serving for defined BI workloads.
- Data APIs: narrowly scoped product interfaces, not arbitrary database passthrough.
- BI: governed metrics, certified datasets and controlled row/column access.
- ML: versioned feature and training datasets with point-in-time correctness.

## 7. Critical design constraints

- Avoid a single shared Gold schema owned by the central platform team; product ownership remains domain-aligned.
- Avoid placing PII into broad event topics when tokenized identifiers suffice.
- Keep AML case details in restricted zones.
- Keep ledger reconciliation and report sign-off as governed workflows.
- Separate experimental ML outputs from approved operational decisions.
