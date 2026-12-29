# 07 — Catalog and Metadata Management

## AWS target

Use AWS Glue Data Catalog as the initial catalog for Iceberg table definitions. The catalog entry is not the data itself; it describes the table and points to the storage/table metadata. Glue integration requires correct table/catalog configuration and compatible engine settings.

## Required table metadata

- Database/domain and table name.
- Product owner, data steward and technical owner.
- Business definition and grain.
- Schema and stable field identifiers as supported by the format.
- Physical location and table format/version.
- Source lineage and transformation version.
- Classification, residency, purpose, retention and access policy.
- Freshness objective and quality rules.
- Snapshot/maintenance policy and support contact.

## Catalog controls

- Restrict create/alter/drop privileges.
- Separate production and non-production catalogs or namespaces where appropriate.
- Require change review for schema, location, ownership or classification changes.
- Monitor missing/stale catalog entries and orphaned storage paths.
- Test restore/recreation of catalog metadata as part of recovery exercises.

## Local proof of concept

The DuckDB + Parquet proof of concept does not create an Iceberg catalog. It writes files and reads them directly. Do not represent its directory structure as a production catalog.
