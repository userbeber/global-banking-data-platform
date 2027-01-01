# 12 — Reference links and version record

Version decision recorded for 2026-12-31:

- Apache Airflow 3.4.1 was announced on 2026-12-11: https://airflow.apache.org/announcements/
- Apache Airflow 3.4.1 stable PyPI metadata lists Python 3.11, 3.12, 3.13 and 3.14: https://pypi.org/project/apache-airflow/
- Official Quick Start documents `airflow standalone`, SQLite, and the four local components; it explicitly says standalone is for development/testing: https://airflow.apache.org/docs/apache-airflow/3.4.1/start.html
- Public DAG authoring APIs are under `airflow.sdk`: https://airflow.apache.org/docs/apache-airflow/3.4.1/public-airflow-interface.html
- TaskFlow and sensor decorator examples: https://airflow.apache.org/docs/apache-airflow/3.4.1/tutorial/taskflow.html
- LocalExecutor parallelism settings: https://airflow.apache.org/docs/apache-airflow/3.4.1/executor/local.html
- Docker Compose quick-start resource caution (not used for this laptop profile): https://airflow.apache.org/docs/apache-airflow/3.4.1/howto/docker-compose/
- Backfill concepts: https://airflow.apache.org/docs/apache-airflow/3.4.1/core-concepts/backfill.html

Install constraint URL:
`https://raw.githubusercontent.com/apache/airflow/constraints-3.4.1/constraints-3.14.txt`

No Airflow image is pulled and no new container is created by this package.
