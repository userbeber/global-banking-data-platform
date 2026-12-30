# 13 — Stage 16 Execution Runbook

1. Confirm Stage 15 containers are running.
2. Activate `.venv`.
3. Install `requirements-stage-16.txt`.
4. Run Stage 16 unit tests.
5. Compile Python modules.
6. Create or verify Kafka topic.
7. Validate and publish the Stage 12 fixture.
8. Run the bounded payment pipeline consumer.
9. Verify local Parquet and remote S3 objects.
10. Review the JSON manifest and quality counts.
11. Inspect Git ignore rules for `.env`, `.venv` and `artifacts/`.
12. Stage source, tests and docs only after all validation passes.

The demo runner can perform steps 6–9 in one child process. Rerun after confirming the prior run has committed its offsets.
