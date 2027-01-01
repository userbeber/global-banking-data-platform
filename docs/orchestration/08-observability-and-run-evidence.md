# 08 — Observability and run evidence

Airflow provides DagRun/task state, task attempt numbers, duration, scheduling delay, logs and dependency visualization. Stage 16 separately records pipeline run IDs, event counts, output object keys and the run manifest. Keep these evidence systems linked by the Airflow run/task logs and the pipeline run ID printed by the existing pipeline command.

Never put event payloads, access keys or passwords into XCom, DAG Params, task labels or log messages. Airflow's SQLite database and task logs are local development evidence, not a production audit store. Production requires centralized, access-controlled and retained logs/metrics, alert routes, data freshness metrics and a tested backup/restore process.
