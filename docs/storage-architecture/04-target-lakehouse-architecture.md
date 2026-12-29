# 04 — Target Lakehouse Architecture

## Logical flow

1. **Sources:** core banking, payment processor, CRM, fraud, AML, lending, ledger, FX and reference services.
2. **Capture:** CDC for approved database sources; Kafka/event APIs for event sources; controlled batch for ledger and reference extracts.
3. **Landing/Bronze:** immutable or append-oriented source evidence in S3; preserve source identifiers, source event time, ingestion time, schema/version, batch ID and checksum.
4. **Silver:** validated, typed, deduplicated and conformed Iceberg tables; apply identity resolution, reference data, CDC merge rules, privacy transformations and data quality gates.
5. **Gold:** business-oriented product tables and aggregates for Customer 360, Payment Intelligence, Fraud, AML, Credit Risk, Financial Consolidation and Regulatory Reporting.
6. **Catalog and governance:** Glue Data Catalog for table discovery; Lake Formation/IAM/KMS and policy processes for access; lineage and ownership metadata integrated into the governance operating model.
7. **Compute:** Glue Spark / EMR Spark for transformations; Athena for interactive SQL; Redshift selectively for serving; SageMaker or another approved ML environment for model workflows.
8. **Operations:** orchestration, data quality, observability, audit, cost management, backup and recovery.

## Trust boundaries

- Source-to-landing: source credentials, network allow-lists, encryption, source throttling and extraction audit.
- Landing-to-curated: schema validation, malware/content checks where applicable, privacy classification, deduplication and quality gates.
- Curated-to-consumer: product-level access, purpose limitation, row/column restrictions and consumer identity.
- Cross-region: explicit residency assessment and approval before replication or access.

## Storage zones

- Bronze is source-aligned and replayable, with restricted access and retention controls.
- Silver is conformed and quality-controlled, with standardized identifiers and event semantics.
- Gold is product-oriented, documented, versioned and supported by service objectives.

A medallion zone is a data-quality and product lifecycle concept. Do not create a new copy for every consumer; define ownership and reuse rules.
