# ADR-0023 — Apache Airflow for workflow orchestration

- Status: Accepted for the local development proof of concept
- Date: 2026-12-31
- Decision owners: Data Platform Engineering

## Context

The platform now has a working Redpanda → Python/DuckDB → SeaweedFS pipeline, automated tests, release controls and a guarded local deployment. Stage 22 needs an orchestration layer for task ordering, scheduling, bounded retries, data readiness, operational visibility and controlled reprocessing. The case-study architecture selects Apache Airflow. The laptop has limited WSL2 memory and already runs Redpanda, SeaweedFS and PostgreSQL.

## Decision

Use Apache Airflow 3.4.1, with a separate Python 3.14 virtual environment and the official release-specific constraints file. For local development use `airflow standalone` with SQLite and LocalExecutor. Limit parallelism and DAG concurrency to one, bind the API/UI to loopback, and store generated runtime data below ignored `artifacts/stage22/`.

Airflow tasks call the existing Stage 16 scripts through the project's existing `.venv/bin/python`. They do not import or duplicate the transformation implementation. The scheduled DAG checks the existing payment consumer group's uncommitted Kafka backlog before launching a bounded consumer batch. The manual smoke DAG intentionally publishes only the committed synthetic fixture.

## Alternatives considered

- Cron: rejected because the project needs dependency graphs, task state, retry policy, sensors and run visibility.
- Prefect/Dagster: capable alternatives, but not chosen because the Group Bank reference architecture already identifies Airflow and the learning materials focus on it.
- Airflow's full Docker Compose CeleryExecutor quick-start: deferred because the additional containers and memory demand would compete with current local services.
- AWS Managed Workflows for Apache Airflow: deferred; no AWS budget/account deployment is authorized for this stage.

## Consequences

Positive:
- Workflow logic is code-reviewed, versioned and tested.
- Tasks are separated by operational responsibility.
- Sensors and bounded retries protect dependencies and reduce unnecessary work.
- The existing pipeline remains reusable outside Airflow.

Trade-offs and limitations:
- Standalone is only for development/testing, not a production deployment.
- SQLite and LocalExecutor are local-only choices; production requires a production metadata database, authentication/RBAC, remote/distributed execution, secrets backend, monitoring, HA and backup/restore design.
- The current Kafka batch pipeline has no business-date partition contract. Backfill requests are planning-only until Stage 23 implements partition-aware, idempotent processing.
- The pipeline uses at-least-once processing semantics; no exactly-once claim is made.
