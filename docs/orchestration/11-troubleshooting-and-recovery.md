# 11 — Troubleshooting and recovery

- **Airflow venv missing:** rerun `install-airflow.sh`; do not install Airflow into `.venv`.
- **Python 3.14 missing:** stop; install/use Python 3.14 in WSL. Do not remove the pin or use `--trusted-host`/TLS bypasses.
- **Airflow UI does not start:** inspect startup logs in the foreground terminal, `artifacts/stage22/airflow-home/logs/`, port 8080 ownership and WSL available memory.
- **Memory guard fails:** do not bypass it. Inspect `free -h` and Docker resource use; close unrelated workloads or adjust WSL memory only after considering Windows host capacity.
- **DAG import error:** run `airflow dags list-import-errors`; inspect the trace. DAG code uses only `airflow.sdk` public imports.
- **Sensor times out:** check Redpanda health, topic name, topic high/low watermarks and the Stage 16 consumer group's committed offset. The sensor does not consume or commit messages.
- **Pipeline task fails:** do not blindly clear/retry it. Review Airflow logs, local run report, output manifest and committed offsets first.
- **Fixture publish task fails:** inspect broker delivery state before manually triggering again; it has retries disabled to prevent duplicate publishing.
- **Wrong data appears:** stop scheduled DAG (keep it paused); do not run backfill. Preserve current evidence for analysis.

Do not run `docker compose down`, `docker volume rm`, `docker system prune`, or remove `bank-postgres-data`, `gbg-redpanda-data` or `gbg-seaweedfs-data` as a troubleshooting shortcut.
