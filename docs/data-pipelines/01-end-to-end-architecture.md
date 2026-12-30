# 01 — End-to-End Pipeline Architecture

## 1. Architectural objective

Convert operational and external data into reliable, governed, reusable data products. The architecture must support global banking domains, cross-border payment monitoring and controlled regulatory reporting while preserving source evidence and accounting semantics.

## 2. Logical flow

1. **Producers:** core banking, customer/CRM, digital channels, payment gateways, cards, loan origination/servicing, general ledger, AML/KYC systems, market/reference providers and approved external feeds.
2. **Ingestion:** CDC for supported relational sources; event streaming for payment lifecycle and risk signals; scheduled file/API/batch ingestion for reference data, snapshots and periodic feeds.
3. **Contract and landing controls:** authenticate producer, validate envelope/schema/version, assign ingestion metadata, record source offsets/file checksums and land immutable raw evidence in Bronze. Rejected records go to a restricted quarantine area with reason codes.
4. **Bronze:** source-faithful payloads and ingestion metadata. Preserve original event time, ingestion time, source identifier and replay coordinates when available.
5. **Silver:** typed, normalized and conformed entities/events; deduplication; late-arrival handling; reference-data enrichment; quality status; privacy classification; historized dimensions where required.
6. **Gold:** product-specific facts, dimensions, aggregates, risk features, customer views, reconciled financial outputs and regulatory-ready datasets.
7. **Serving:** governed lakehouse tables, BI semantic models, controlled APIs, approved feature stores/exports and regulatory delivery zones.
8. **Operations:** lineage, quality, freshness, volume, lag, cost, security/audit events and incident management across every layer.

## 3. Target technology mapping

| Capability | Target reference pattern | Local development equivalent / boundary |
|---|---|---|
| Source databases | Banking operational databases | Existing synthetic PostgreSQL 16 container |
| CDC | Debezium or AWS DMS into Kafka-compatible transport | Simulated change files/events until a local CDC service is deliberately added |
| Event transport | Kafka / managed Kafka service | Not assumed installed in the current laptop environment |
| Object storage | AWS S3 | Local filesystem for the current small proof of concept |
| Table format | Apache Iceberg | Stage 11 DuckDB + Parquet only; not Iceberg |
| Processing | Spark batch and Structured Streaming | Python + DuckDB for small deterministic examples |
| SQL transformation | dbt-style versioned SQL models | SQL scripts and tests in the repository |
| Orchestration | Airflow / managed Airflow | Not assumed installed; design and DAG implementation follow later |
| Catalogue | Glue-compatible catalogue | Repository schemas/docs and local metadata for development |
| Query / serving | Athena/Trino and governed service interfaces | DuckDB queries and controlled local outputs |
| Delivery | APIs, BI, features, approved extracts | Synthetic files/tables only |

The AWS entries are a reference mapping, not a deployment instruction. Do not create paid resources for this stage.

## 4. Non-negotiable design principles

- Contract-first: producers publish and version schemas; consumers declare compatible versions.
- Immutable evidence: never overwrite raw source evidence as a correction strategy.
- Idempotent processing: rerunning the same input range must not create duplicate business effects.
- Explicit rejection: invalid records are counted, isolated and traceable; no silent drop.
- Event-time awareness: retain event time and ingestion time; handle late and out-of-order arrivals.
- Financial precision: monetary values remain integer minor units or fixed-precision decimals, never binary floating point for financial controls.
- Currency correctness: never sum unlike currencies without an explicit, dated FX conversion rule.
- Product ownership: each Gold output has a named accountable role, consumers, contract, SLO and support path.
- Least privilege and minimization: only required sensitive attributes cross each boundary.
- Reconciliation: compare source and target control totals before release of critical financial products.

## 5. Workload split

Use event-driven/streaming processing only where business decisions require low latency (payment lifecycle, fraud signals and selected AML triggers). Use scheduled batch for periodic reference refreshes, customer/account snapshots, credit portfolio calculations, financial close and regulatory report preparation. CDC can feed both near-real-time consumers and later batch compaction/reconciliation workflows.

## 6. Scale boundaries

The 50m customer, 100m account and 100m transaction/day assumptions are architecture sizing inputs. The laptop's small synthetic fixtures validate correctness and developer workflow only. Performance claims require representative load tests in an appropriately sized environment.
