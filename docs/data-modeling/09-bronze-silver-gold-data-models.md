# 09 — Bronze, Silver and Gold Data Models

## Bronze — source evidence

- Preserve source payload or source extract with controlled immutability and retention.
- Capture source system, source key, source event ID where available, extraction/ingestion time, batch/run ID, schema version and file/object metadata.
- Do not silently deduplicate or overwrite conflicting source evidence.
- Restrict raw sensitive data; tokenization or masking may be required before broad access.

## Silver — validated canonical data

- Apply schema and contract validation.
- Standardize timestamps, currencies, codes and identifiers.
- Deduplicate using source-specific event identity and idempotency rules.
- Quarantine invalid records with reason codes and lineage.
- Apply governed entity resolution and effective-time semantics.
- Reconcile counts and financial control totals with the source.

## Gold — business data products

- Publish governed product tables and semantic models at declared grain.
- Apply data minimization and role/region-based access.
- Define freshness, completeness, correctness and availability objectives.
- Keep product-specific rules separate from shared canonical semantics.
- Record model version, lineage, owner and consumer contract.

## Layer transition gates

A record moves from Bronze to Silver only after schema, identity, quality and security checks. Silver-to-Gold publication requires product-owner acceptance, reconciliation evidence, freshness validation and authorization checks.

## Local versus AWS

The local SQL schemas demonstrate canonical and analytical structures in PostgreSQL. The target lakehouse maps Bronze/Silver/Gold to S3 + Iceberg + Glue Catalog. The local relational database is not itself proof of the AWS medallion architecture.
