# 08 — Local installation and safe operations

1. Confirm `main` is clean and synchronized with `origin/main`.
2. Keep Airflow stopped and both DAGs paused.
3. Create `feat/stage-23-data-readiness` from updated `main`.
4. Extract this package at the repository root using `unzip -n`.
5. Make the readiness scripts executable and update `PACKAGE_INDEX.md` using the supplied idempotent helper.
6. Activate the existing project `.venv`; do not source the Airflow environment into this shell.
7. Run Stage 23 focused unit tests and Python compilation.
8. Inspect the staged files before committing. Never stage `.env`, `artifacts/`, Airflow home/venv, SQLite DBs, logs, generated data or Terraform state.

This package's `evaluate-readiness.py` reads two JSON files and prints a decision. It does not contact Kafka, Airflow, SeaweedFS or PostgreSQL. Its sample evidence is synthetic and must not be treated as live evidence.

Do not enable execution, publish test events, reset offsets, run backfills, unpause DAGs, delete volumes or run `terraform apply` during initial installation.
