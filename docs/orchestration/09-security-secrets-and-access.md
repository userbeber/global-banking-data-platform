# 09 — Security, secrets and access

- API server binds to `127.0.0.1`; do not change it to `0.0.0.0` for this lab.
- The first standalone startup generates a local admin password. Keep it private. It is stored below ignored `artifacts/stage22/airflow-home/`.
- Airflow config, SQLite database, task logs, generated password and Airflow venv remain under ignored `artifacts/stage22/`.
- Airflow DAGs use no embedded secrets and no hard-coded credentials.
- The existing Stage 16 settings loader reads `infra/local/.env` at pipeline task runtime. Stage 22 scripts check file permissions but never print or stage the contents.
- The DAG runs existing pipeline commands with the project's `.venv`; the Airflow venv remains separate.
- Only synthetic contract fixtures may be used. No genuine bank/customer/account/card/payment data.
- No change to PostgreSQL roles, databases, schemas or tables is permitted by this stage.
