# 02 — Airflow runtime and resource profile

## Pinned components

- Apache Airflow: `3.4.1`
- Python: `3.14`
- Constraints: `constraints-3.4.1/constraints-3.14.txt`
- Executor: `LocalExecutor`
- Metadata: SQLite WAL managed by Airflow standalone

## Laptop guardrails

The local profile sets `parallelism=1`, `max_active_runs_per_dag=1`, `max_active_tasks_per_dag=1` and one DAG parsing process. The start script requires at least 4096 MiB of currently available WSL memory before startup. Apache Airflow documentation recommends at least 4 GB of memory, and this project uses a 4 GiB available-memory gate as a conservative guardrail because Redpanda, SeaweedFS and PostgreSQL are already running in the same WSL environment. Do not bypass the gate if it fails; check `free -h` and reduce unrelated workloads first.

The Airflow Docker quick-start is aimed at learning and exploration, not production, and says Docker should have at least 4 GB (ideally 8 GB). Because this laptop already uses multiple containers, the local standalone method avoids adding the full Airflow Compose stack. Airflow standalone itself is also documented for development/testing only.

## Paths

`AIRFLOW_HOME`, config, SQLite, generated password, logs and Airflow venv are all below the ignored `artifacts/stage22/` directory. Never commit this directory.
