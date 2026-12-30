# GLOBAL BANKING GROUP — STAGE 16
## Develop the Data Platform and Pipelines

### 1. Objective

Implement the first end-to-end payment-event data pipeline on the Stage 15 local infrastructure:
1. Validate a payment event against the Stage 12 `payment-event-v1` JSON Schema.
2. Publish it to the Redpanda Kafka API.
3. Consume it with a bounded Python consumer.
4. Persist the original event in the SeaweedFS S3-compatible Bronze zone.
5. Use DuckDB to create Silver Parquet and a currency-grain Gold summary.
6. Upload Silver and Gold outputs to object storage.
7. Persist a run manifest, then commit consumed Kafka offsets.
8. Verify local Parquet files and remote object keys.

### 2. Local architecture

- Kafka bootstrap: `localhost:19092`.
- Topic: `global-banking.payment.events.v1`.
- S3 endpoint: `http://127.0.0.1:8333`.
- S3 bucket: read from the existing `infra/local/.env` (`S3_BUCKET`).
- Local analytics engine: DuckDB 2.0.1.
- Contract schema: `schemas/json/payment-event-v1.schema.json`.
- Raw event fixture: `data/contracts/examples/payment-event-v1-valid.json`.

### 3. Prerequisites

- Stage 15 services are running: `gbg-redpanda`, `gbg-seaweedfs` and the existing `bank-postgres`.
- The existing `infra/local/.env` exists and remains Git-ignored.
- Python 3.14.4 and the repository `.venv` are available.
- DuckDB 2.0.1 is already installed from Stage 11.
- Do not add real customer, account or payment information. Use synthetic fixtures only.

### 4. Install dependencies

```bash
# Navigate to the project root.
cd ~/projects/global-banking-data-platform

# Activate the existing project virtual environment.
source .venv/bin/activate

# Install the pinned Stage 16 dependencies.
python -m pip install -r requirements-stage-16.txt

# Verify the installed package versions.
python -m pip show confluent-kafka boto3 duckdb jsonschema
```

`confluent-kafka==2.16.1` has a CPython 3.14 Linux x86-64 wheel. If WSL package downloads fail with TLS errors, do not disable TLS verification or use `--trusted-host`; use a trusted browser download and verify checksums, or troubleshoot the TLS path.

### 5. Run unit tests before connecting to services

```bash
# Run Stage 16 unit tests.
python -m unittest discover -s tests -p 'test_stage16_pipeline.py' -v

# Compile the Stage 16 Python modules and scripts.
python -m compileall -q src/global_banking_pipeline scripts/pipeline tests/test_stage16_pipeline.py

# Report successful compilation.
echo "PASS: Stage 16 Python compilation"
```

### 6. Verify Stage 15 services

```bash
# Confirm Redpanda is running.
docker ps --filter "name=^gbg-redpanda$"

# Confirm SeaweedFS is running.
docker ps --filter "name=^gbg-seaweedfs$"

# Verify the Redpanda cluster.
docker exec gbg-redpanda rpk cluster info

# Verify the S3 endpoint accepts connections.
curl --silent --output /dev/null --write-out 'S3 HTTP status: %{http_code}\n' http://127.0.0.1:8333/
```

The unauthenticated S3 request may return HTTP 403; that is consistent with the authentication configuration. The Python pipeline uses the private local credentials from `infra/local/.env`.

### 7. Execute the end-to-end demo

The demo runner is a separate Bash script. Run it as a child process; do not paste its contents directly into your interactive shell.

```bash
# Navigate to the repository root.
cd ~/projects/global-banking-data-platform

# Run the complete Stage 16 demonstration.
bash scripts/pipeline/run-stage16-demo.sh
```

The demo:
- Ensures the payment-event topic exists.
- Validates and publishes the Stage 12 synthetic fixture.
- Consumes one event from the topic.
- Writes the original JSON to Bronze.
- Builds Silver and Gold Parquet outputs with DuckDB.
- Uploads data products to SeaweedFS.
- Writes a run manifest to `control/manifests/`.
- Commits the Kafka offset only after outputs and manifest are persisted.
- Verifies the output artifacts.

### 8. Inspect outputs

Local outputs are written under the ignored `artifacts/stage16/` directory. S3 object keys follow:
- `bronze/payments/...`
- `silver/payments/...`
- `gold/payment_currency_summary/...`
- `quarantine/payments/...`
- `control/manifests/...`

To verify the latest local and remote outputs:

```bash
# Run the latest pipeline output verifier.
python scripts/pipeline/verify_latest_run.py
```

### 9. Reliability semantics

The consumer disables auto-commit. It persists Bronze, Silver, Gold and the manifest before committing the consumed offsets. This is an at-least-once design, not an exactly-once end-to-end guarantee. A crash between object upload and offset commit can cause redelivery. Bronze object keys are based on Kafka topic/partition/offset and therefore stable for the same source record. Product outputs are run-scoped and should be deduplicated or superseded by a later curated publication policy.

Invalid JSON or contract-invalid messages are written to Quarantine before their offsets are committed. If storage or transformation fails, the pipeline exits without acknowledging pending offsets.

### 10. Financial and data-quality rules

- Validate every event against the committed Stage 12 JSON Schema.
- `amount_minor_units` must remain an integer.
- Gold totals are grouped by `currency_code`; currencies are never summed together.
- `amount_major_units_derived` is a display derivation using a two-decimal assumption for this synthetic sample. Production currency-specific exponent handling requires an approved reference-data table.
- Duplicate event IDs with identical payloads are deduplicated within the current processing batch.
- Conflicting payloads using the same event ID are quarantined.
- No real FX conversion, fraud decision, AML conclusion or accounting posting is performed.

### 11. PostgreSQL boundary

This stage does not create, alter, truncate or delete any PostgreSQL tables or schemas. The existing `bank-postgres` container and `bank-postgres-data` volume remain separately managed and untouched. Database integration can be added after reviewing exact source tables and read-only extraction requirements.

### 12. Limits

This is a small, single-broker, local pipeline demonstration. It does not prove production throughput, availability, multi-AZ resilience, enterprise identity integration, regulatory compliance or production disaster recovery. Spark, Airflow, Iceberg, schema registry registration, CI/CD and infrastructure hardening belong to later build stages.

### 13. Git safety

Do not commit:
- `.env` files or local secrets.
- `artifacts/` generated data.
- `.venv/` or `__pycache__/`.
- Terraform state or downloaded provider binaries.

Commit source code, tests, requirements, docs, diagrams and lock files only.
