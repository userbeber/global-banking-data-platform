# 07 — Integration and End-to-End Testing

## Current component boundary

The local payment slice is:

`Synthetic payment event → JSON Schema validation → Kafka/Redpanda → Bronze S3-compatible object → DuckDB Silver → DuckDB Gold → run manifest`

The standard CI tests do not require running containers. This keeps pull requests predictable and fast.

## Optional local integration exercise

`scripts/testing/run-local-service-integration.sh` is a guarded wrapper around the existing Stage 16 end-to-end demo. It requires the developer to set `STAGE19_CONFIRM_LOCAL_DATA_WRITES=YES`, an active `.venv`, the ignored local `.env` file, and already-running `gbg-redpanda` and `gbg-seaweedfs` containers. It does not start or stop services.

The existing demo produces a synthetic event, consumes a bounded batch, writes to the S3-compatible local store, transforms to Parquet and verifies the most recent run. It will create synthetic Kafka/object-store data and ignored files under `artifacts/`; use it only when those writes are intended.

## What this proves

A successful local run proves the tested path worked against the particular local versions and configuration used at that time. It does not prove AWS service behavior, production security, high availability or production volume handling.
