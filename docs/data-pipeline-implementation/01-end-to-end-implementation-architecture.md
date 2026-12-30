# 01 — End-to-End Implementation Architecture

## Processing path

Stage 12 payment event fixture → contract validator → Python Kafka producer → Redpanda topic → bounded Python consumer → S3 Bronze → DuckDB standardization → Silver Parquet → currency-grouped Gold Parquet → S3 publication → run manifest → Kafka offset commit.

## Module responsibilities

- `settings.py`: loads safe settings and the existing ignored Stage 15 local environment file.
- `contract.py`: validates against the committed Stage 12 JSON Schema.
- `storage.py`: creates a Boto3 S3 client with the SeaweedFS custom endpoint.
- `transform.py`: reads NDJSON with DuckDB and writes Silver/Gold Parquet.
- `publish_payment_event.py`: publishes contract-valid synthetic events.
- `run_payment_pipeline.py`: consumes, validates, persists, transforms, manifests and acknowledges.
- `verify_latest_run.py`: checks local Parquet outputs and remote object keys.

## Data boundaries

Original event bytes go to Bronze. Contract-invalid messages go to Quarantine. Silver adds source and pipeline metadata and normalized amount fields. Gold aggregates by currency. The existing PostgreSQL schemas remain untouched.
