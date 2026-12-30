# Stage 13 — Design Data Pipelines and Data Products

## Global Banking Group — Enterprise Data Platform

**Purpose:** turn the enterprise architecture, data models, storage decisions and Stage 12 data contracts into an implementable pipeline and data-product design.

This package is a design deliverable. It does not install or deploy Kafka, Spark, Airflow, AWS services or a production Schema Registry. Pipeline implementation and executable orchestration belong to later build stages (especially Stage 16). The design deliberately supports a local-first development workflow and an AWS-compatible target architecture without creating cloud charges.

## Business scope

The design supports the seven enterprise data products: Customer 360, Payment Intelligence, Fraud Detection Intelligence, AML Investigation Intelligence, Credit Risk Intelligence, Global Financial Consolidation and Regulatory Reporting. Fraud Detection Intelligence is the flagship use case, with cross-border payments as a priority flow.

All examples are synthetic. Do not place real customer, account, payment, identity or investigation records in this repository.

## Package contents

- `docs/data-pipelines/` — pipeline architecture, inventory, ingestion, batch and streaming design, orchestration, mappings, medallion transformations, product specifications, serving, resilience, financial controls, cost/performance, testing, operations and interview narrative.
- `docs/diagrams/` — editable Mermaid architecture, sequence, dependency and lineage diagrams.
- `docs/data-pipelines/*.csv` — structured pipeline inventory, source-to-target mappings and data-product catalog.
- `docs/adr/0014-...md` — the architecture decision record.
- `docs/roadmap/stage-12-package-index.md` — preserved Stage 12 package index.
- `docs/roadmap/stage-13-acceptance-criteria.md` — completion criteria.
- `PACKAGE_INDEX.md` — the current Stage 13 package index.

## Important design boundaries

1. The local Stage 11 implementation is a DuckDB + Parquet medallion proof of concept. It is not Apache Iceberg and does not prove production-scale throughput, multi-writer transactions or streaming behaviour.
2. The target AWS pattern uses object storage with Apache Iceberg tables, a catalog, scalable Spark processing, Kafka-compatible event transport and workflow orchestration. Exact service selection must follow the previously approved Stage 9 architecture and Stage 11 storage decision.
3. Stage 12 supplies the payment-event contract baseline and compatibility checks. Do not invent or silently change event fields; implementation must read the committed JSON Schema files.
4. The 50-million-customer, 100-million-account and 100-million-transactions-per-day figures are enterprise design scale targets, not data volumes generated on the laptop.
5. Service objectives and retention requirements must inherit the approved Stage 7 SLAs/SLOs, RTOs/RPOs and applicable legal requirements. This package does not override them.
6. Pipelines must be idempotent, auditable, replayable and explicit about rejected data. Never silently drop financial events.

## Local repository integration

Extract this archive at the repository root, preserving the folder structure. Review `PACKAGE_INDEX.md` and the archived Stage 12 index, then run the verification commands provided in the accompanying instructions. Do not commit until all checks pass.

## Stage 13 outcome

At the end of this stage the team should be able to explain, for every data product: who consumes it, what its grain and interface are, which source data feeds it, how that data is ingested and transformed, how dependencies are scheduled, how failures are recovered, how correctness is reconciled, and how its service objectives are measured.
