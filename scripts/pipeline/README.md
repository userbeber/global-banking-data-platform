# Stage 16 Pipeline Scripts

Run the demo as a child process after activating `.venv`:
`bash scripts/pipeline/run-stage16-demo.sh`.

Individual steps:
- `prepare-topic.sh`: idempotently create or inspect the payment topic.
- `publish_payment_event.py`: schema-validate and publish the Stage 12 fixture.
- `run_payment_pipeline.py`: consume and implement Bronze/Silver/Gold.
- `verify_latest_run.py`: verify latest local Parquet and S3 objects.

Long-running or failure-prone scripts should be run as separate processes, not pasted directly into an interactive terminal.
