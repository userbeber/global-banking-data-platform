# 01 — Orchestration architecture

Airflow is the **control plane**, not the data processing engine or Kafka broker. It creates DagRuns, schedules tasks and enforces dependencies. The existing Stage 16 Python application performs the actual Kafka read, contract validation, Bronze persistence, DuckDB Silver/Gold transformation and SeaweedFS publication.

## Runtime boundaries

- Airflow runs on the WSL2 host inside `artifacts/stage22/airflow-venv/`.
- The Stage 16 pipeline runs using the existing `.venv/bin/python`.
- Redpanda and SeaweedFS remain in the existing `global-banking-local-infrastructure` Compose project.
- The Airflow metadata DB is a separate SQLite file under `artifacts/stage22/airflow-home/`.
- `bank-postgres` is not the Airflow metadata database and is not contacted by these DAGs.

## Execution path

`Airflow DAG → task subprocess → Stage 16 script → Redpanda / SeaweedFS → run report → verification task`.

Tasks pass small control metadata only. Event payloads and Parquet files are not passed through XCom. Secrets are not placed in DAG parameters, task arguments or XCom.
