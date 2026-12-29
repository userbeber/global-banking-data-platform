# ADR-0011: Enterprise Banking Data Modeling Standards

- **Status:** Proposed baseline for portfolio implementation
- **Date:** 2026-12-29
- **Decision owners:** Domain Data Owners, Enterprise Data Architect, Data Platform Lead

## Context

The Global Banking Group integrates heterogeneous core banking, payment, CRM, fraud, AML, lending, ledger and reference sources across regions. The platform needs stable business meaning, explicit grain, temporal correctness, financial integrity, privacy controls and traceable product models.

## Decision

1. Define domain-owned conceptual and logical models before physical implementation.
2. Use a canonical Silver model with stable enterprise surrogate IDs and source-qualified business keys.
3. Separate Party from Customer and Account from Account-Party relationship.
4. Preserve payment events as append-oriented lifecycle evidence.
5. Model money using fixed precision and explicit currency; retain FX rate provenance and effective time.
6. Use SCD Type 2 selectively for attributes requiring historical state reconstruction.
7. Publish Gold products using explicit fact grain and conformed dimensions.
8. Map target Bronze/Silver/Gold layers to S3 + Iceberg + Glue Catalog; use PostgreSQL only as a local reference implementation.
9. Maintain editable Mermaid diagrams and versioned SQL DDL.
10. Enforce model ownership, classification, retention, lineage, compatibility and approval controls.

## Alternatives considered

- **Source-aligned tables only:** rejected as the sole model because cross-source analytics and data product semantics would remain inconsistent.
- **One universal denormalized customer table:** rejected because it confuses Party, Customer and Account relationships and creates update anomalies.
- **Data Vault as the default for every layer:** not selected because it adds complexity and does not replace product-oriented Gold models.
- **PostgreSQL as the enterprise-scale lakehouse:** rejected; it is used only for local relational teaching and integrity checks.

## Consequences

The design makes source lineage, cross-domain integration and temporal logic explicit. It requires domain governance, crosswalk management, schema-change control and reconciliation. Physical partitioning, compaction, query performance and distributed execution remain subject to workload testing in a cloud implementation.

## Validation

Stage 10 is accepted when conceptual/logical/physical models, diagrams, DDL, grain statements, temporal rules, privacy controls and product traceability are reviewed; SQL applies successfully to the local PostgreSQL reference database; and validation queries execute without SQL errors.
