# 05 — Repository Content and Data Versioning

## Git should contain

Source code, SQL, tests, CI definitions, container and infrastructure source, provider lock files, sanitized examples, schemas/contracts, architecture decisions, runbooks, and small synthetic fixtures.

## Git must not contain

Real banking records, personal data, payment payloads from production, credentials, private keys, local `.env` files, Terraform state, local virtual environments, logs with secrets, generated Parquet/ORC/Avro outputs, and temporary run directories.

## Data versioning boundary

Git version-controls the **definition** of data products: schemas, transformations, quality rules, contracts, and lineage configuration. It does not version or replace the lakehouse's governed datasets. Dataset snapshots, retention, access policies, and replay must be managed by the storage/table/catalog architecture and audited separately.

## Migration discipline

Database schema changes should be append-only, reviewed SQL migrations with a clear forward and rollback strategy. Do not edit previously deployed migration history as a shortcut. For the existing local PostgreSQL instance, do not reset, recreate, or drop the `bank-postgres-data` volume as part of Stage 17.
