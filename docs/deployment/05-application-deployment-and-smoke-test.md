# 05 — Application Deployment and Smoke Test

## Application packaging model

The current application is a Python pipeline executed as a bounded process, not a long-running web service. Stage 21 therefore uses the existing repository `.venv` and the Stage 16 entry point rather than creating a second application container.

## Smoke-test command

```bash
# Navigate to the repository root.
cd ~/projects/global-banking-data-platform

# Activate the project's existing virtual environment.
source .venv/bin/activate

# Run the explicit synthetic-data deployment smoke test.
bash scripts/deployment/smoke-test-local.sh
```

The smoke test first verifies the two infrastructure services and then invokes `scripts/pipeline/run-stage16-demo.sh`. The Stage 16 demonstration produces synthetic Kafka input, Bronze/Silver/Gold objects and run evidence. It creates local outputs in the ignored `artifacts/` directory and writes to the existing local object store.

## Data safety

- Only the committed synthetic fixture is published.
- No PostgreSQL table or schema is modified.
- Existing Kafka topics and object-store data are not deleted.
- Repeated smoke tests create additional run evidence. They do not clean older outputs.

A passing smoke test demonstrates the narrow local path only; it is not a production throughput or availability benchmark.
