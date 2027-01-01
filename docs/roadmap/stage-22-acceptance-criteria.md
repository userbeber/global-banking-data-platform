# Stage 22 acceptance criteria

- [ ] Stage 22 package installed additively on `feat/stage-22-orchestration`.
- [ ] Airflow 3.4.1 installed in separate `artifacts/stage22/airflow-venv/` using the official Python 3.14 constraints file.
- [ ] Existing project `.venv` unchanged.
- [ ] WSL available-memory guard passes before Airflow start.
- [ ] API server binds to `127.0.0.1:8080`.
- [ ] Standalone startup completes and UI is reachable locally.
- [ ] Both DAGs load without import errors and are paused upon creation.
- [ ] Manual smoke DAG publishes one synthetic fixture, executes the bounded Stage 16 pipeline and verifies outputs.
- [ ] Scheduled DAG sensor observes backlog without consuming or committing Kafka offsets.
- [ ] Scheduled DAG remains paused pending Stage 23 data-arrival/SLO design.
- [ ] All Stage 22 and full repository tests pass.
- [ ] Full local CI passes.
- [ ] Git staging excludes `.env`, Airflow virtualenv/home, SQLite, passwords, logs, artifacts, local data and Terraform state.
- [ ] Pull request merged using the established squash-only process.
