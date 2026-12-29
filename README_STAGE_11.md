# Stage 11 — Choose the Data Lake, Data Warehouse or Lakehouse Architecture

## Purpose

This stage records the storage architecture decision for the Global Banking Group portfolio and provides a small, executable local proof of concept.

## Decision summary

**Selected target: Lakehouse architecture using Apache Iceberg tables stored as Parquet files on Amazon S3, registered in the AWS Glue Data Catalog.** AWS Glue / EMR Spark are the primary transformation options; Athena is the initial serverless SQL query option. Redshift remains an optional serving/warehouse layer when workload isolation, concurrency, or dimensional serving justifies it.

**Local proof of concept: DuckDB + Parquet files with Bronze, Silver and Gold folders.** This validates columnar file handling and medallion transformations on a laptop. It is explicitly **not** an Apache Iceberg implementation: it does not prove Iceberg catalog commits, snapshot isolation, time travel, optimistic concurrency, or table maintenance. Those capabilities belong to the target AWS/Iceberg implementation and require a separate integration test.

## Included deliverables

- Architecture comparison and decision rationale.
- Lakehouse target architecture and AWS-to-local mapping.
- Data layout, file formats, catalog, partitioning, compaction and lifecycle standards.
- Security, governance, cost, DR and query-serving considerations.
- Editable Mermaid diagram.
- Small DuckDB/Parquet medallion proof of concept with synthetic CSV input, automated assertions and Parquet outputs.

## Prerequisites

- Ubuntu WSL2 and Python 3.11 or newer.
- The project's existing Python virtual environment is recommended.
- Internet access for installing DuckDB into the virtual environment.
- No AWS account, AWS credentials, or Docker service is required for the local proof of concept.

## Install and run

Run from the repository root after extracting this package into the repository:

```bash
# Activate the project's existing Python virtual environment.
source .venv/bin/activate

# Install the isolated storage proof-of-concept dependency.
python -m pip install -r requirements/lakehouse-poc.txt

# Add generated proof-of-concept output to Git's ignore rules once.
grep -qxF '/artifacts/lakehouse-poc/' .gitignore || printf '\n# Generated Stage 11 lakehouse proof-of-concept output.\n/artifacts/lakehouse-poc/\n' >> .gitignore

# Run the local Bronze/Silver/Gold Parquet proof of concept.
python scripts/build_lakehouse_poc.py

# Inspect the generated proof-of-concept report.
cat artifacts/lakehouse-poc/validation-report.json
```

The script recreates only `artifacts/lakehouse-poc/`. It does not modify or delete the PostgreSQL database, source fixtures, or other project data.

## Expected local result

- 3 synthetic customer rows in Bronze and Silver.
- 6 payment source rows in Bronze, including one intentional replay duplicate.
- 5 distinct payment events in Silver after deterministic de-duplication.
- 5 Gold daily/country/currency/status aggregate rows.
- Zero invalid amounts, null event keys, or duplicate Silver event keys in the supplied fixture.
- Parquet files readable by DuckDB.

These are fixture-level expectations, not production volume or performance claims.

## Suggested Git workflow

After the proof of concept succeeds, stage and inspect the files. Do not commit a failed or unreviewed run. Generated files under `artifacts/lakehouse-poc/` must remain ignored; source CSV fixtures and code should be committed.

```bash
# Stage the Stage 11 installation guide.
git add README_STAGE_11.md

# Stage the Stage 11 storage architecture documentation.
git add docs/storage-architecture/

# Stage the editable architecture diagram.
git add diagrams/storage-architecture/

# Stage the architecture decision record and acceptance criteria.
git add docs/adr/0012-lakehouse-storage-architecture.md docs/roadmap/stage-11-acceptance-criteria.md

# Stage the reproducible local proof-of-concept source files.
git add data/lakehouse-poc/source/ scripts/build_lakehouse_poc.py requirements/lakehouse-poc.txt

# Stage the generated-output ignore rule.
git add .gitignore

# Check staged whitespace and summarize the changes.
git diff --cached --check
git diff --cached --stat

git status --short --branch
```

## Scope boundary

Stage 11 selects the storage and table architecture. Stage 12 will define data contracts, schemas and schema evolution in more detail. Later stages will implement ingestion, transformation, orchestration, governance and AWS deployment. Do not describe this DuckDB/Parquet proof of concept as a deployed AWS lakehouse.
