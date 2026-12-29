# Stage 10 — Define Data Domains and Data Models

## Purpose

This stage converts the Global Banking Group's business domains and data products into governed conceptual, logical, physical and analytical data models. It establishes canonical identifiers, relationships, temporal history, data quality constraints and Bronze/Silver/Gold responsibilities.

## Contents

- `docs/data-modeling/` — modeling standards, domain taxonomy, conceptual/logical/physical models, dimensional modeling, history, master/reference data, medallion layers, governance and traceability.
- `diagrams/data-models/` — editable Mermaid diagrams.
- `sql/ddl/` — PostgreSQL 16-compatible reference DDL for a small local implementation.
- `sql/seed/` — small repeatable synthetic banking fixtures for local validation.
- `sql/validation/` — integrity and reconciliation queries.
- `scripts/validate_stage10_sql.sh` — applies the DDL and optionally runs checks against an existing PostgreSQL container.

## Important scale and implementation boundary

The bank's 50-million-customer, 100-million-account and 100-million-daily-transaction figures are enterprise design assumptions. They are not generated or stored at that scale on the developer laptop. The SQL model is a deliberately small, executable reference implementation. A production deployment would partition, distribute and govern storage according to measured workload, retention, locality and recovery requirements.

The local physical model uses PostgreSQL as an operational/canonical-model teaching database. It is not presented as a substitute for the target S3 + Iceberg lakehouse. The AWS reference mapping is documented separately.

## Prerequisites

- Ubuntu WSL2.
- Git.
- Docker Engine reachable from Ubuntu.
- A running PostgreSQL 16 container, or another PostgreSQL 16-compatible endpoint.

## Run the DDL against an existing PostgreSQL container

Set the container name and credentials to match your environment. Never commit real passwords or customer information.

```bash
# Navigate to the project repository.
cd ~/projects/global-banking-data-platform

# Set the name of the already-running PostgreSQL container.
export PG_CONTAINER=bank-postgres

# Set the PostgreSQL database name used for local development.
export PG_DATABASE=banking_dev

# Set the PostgreSQL user used for local development.
export PG_USER=bankdev

# Apply the schemas and reference tables, followed by the banking entities and analytics model.
bash scripts/validate_stage10_sql.sh
```

The script expects a PostgreSQL container to be running and reachable through `docker exec`. It applies DDL and loads the small synthetic fixture set. It does not create, start or delete a database container. See `docs/data-modeling/17-local-sql-implementation-and-runbook.md` for a complete example of starting a disposable local database safely.

## Review and validate

```bash
# Check all staged Stage 10 changes for whitespace problems.
git diff --cached --check

# Review the staged file summary.
git diff --cached --stat

# Display the current branch and staged files.
git status --short --branch
```

Do not commit until the package has been extracted and reviewed.

## Modeling rules

1. Every table and analytical fact must have an explicitly stated grain.
2. Identifiers are stable, source-qualified where necessary, and never assume business keys are globally unique.
3. Monetary amounts always carry a currency code; conversion records identify the rate, rate type, source and effective time.
4. Event time and ingestion/processing time are separate fields.
5. Historical changes use explicit effective-time semantics; SCD Type 2 is not applied indiscriminately to every attribute.
6. Sensitive identifiers are tokenized or represented by non-reversible tokens in this portfolio implementation. No real personal data is used.
7. Bronze preserves source evidence, Silver applies validated canonical semantics, and Gold serves governed business products.
8. DDL is a reference implementation; scale-out physical design must be validated with workload tests before production claims are made.
