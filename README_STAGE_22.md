# GLOBAL BANKING GROUP — STAGE 22
## Implement Workflow Orchestration with Apache Airflow

### 1. Objective

Stage 22 introduces a workflow control plane for the existing Global Banking Group payment-event pipeline. Apache Airflow coordinates when work may run, task order, bounded retries, data readiness, run parameters, concurrency, and output verification. The existing Stage 16 Python pipeline remains the execution engine for Kafka consumption, contract validation, Bronze/Silver/Gold processing, and object-store publication.

This package is a local WSL2 learning deployment. It does not create an AWS environment, change the PostgreSQL database, recreate the Redpanda or SeaweedFS containers, or delete any persistent volume.

### 2. Technology decision

- **Orchestrator:** Apache Airflow 3.4.1, pinned to the stable release used for this stage.
- **DAG authoring:** Airflow 3 public Task SDK (`airflow.sdk`) and TaskFlow API.
- **Local runtime:** `airflow standalone`, dedicated virtual environment under ignored `artifacts/stage22/`, SQLite metadata database, `LocalExecutor` with parallelism limited to one task.
- **UI binding:** `127.0.0.1:8080` only.
- **Pipeline runtime:** existing project `.venv/bin/python`; Airflow runs the existing Stage 16 scripts as subprocesses.
- **Streaming/storage:** existing Redpanda and SeaweedFS services.

The installed Airflow runtime is isolated from the existing `.venv`. Airflow dependencies must not be installed into the project's Stage 16/Stage 21 virtual environment.

Airflow 3.4.1 supports Python 3.14. The official Airflow constraints file for Python 3.14 is used during installation. See `docs/orchestration/12-reference-links-and-version-record.md`.

### 3. Why standalone for this laptop

Your computer has 15.3 GB host RAM and WSL2 has previously been configured with approximately 7.8 GiB. The normal Airflow Docker Compose quick-start contains a larger multi-container stack and its official guide recommends at least 4 GB for Docker, ideally 8 GB. To avoid adding another multi-container workload beside Redpanda, SeaweedFS and PostgreSQL, this stage uses Airflow's documented local standalone mode on the WSL host. Standalone launches the API server, scheduler, DAG processor and triggerer together using SQLite. It is for development and testing only, not production.

The start script applies project-local guardrails: one task slot, one active run per DAG, one parsing process, and at least 4096 MiB of currently available WSL memory. Airflow documentation recommends at least 4 GB of memory; the pre-start availability gate is intentionally conservative because the existing Redpanda, SeaweedFS and PostgreSQL services share the WSL environment. If the gate fails, do not bypass it; inspect current WSL memory and reduce unrelated workloads first.

### 4. Architecture

```text
                  Airflow 3.4.1 (WSL2 host)
       ┌────────────────────────────────────────────┐
       │ API server / UI 127.0.0.1:8080             │
       │ Scheduler · DAG processor · Triggerer      │
       │ SQLite metadata · LocalExecutor (1 slot)   │
       └──────────────────────┬─────────────────────┘
                              │ TaskFlow tasks
                              ▼
       ┌────────────────────────────────────────────┐
       │ Existing project .venv and Stage 16 scripts│
       │ preflight → topic → data-ready sensor      │
       │ → bounded consumer → output verifier       │
       └───────────────┬──────────────────┬─────────┘
                       │                  │
                       ▼                  ▼
             Redpanda/Kafka          SeaweedFS S3
             127.0.0.1:19092         127.0.0.1:8333
                       │                  │
                       └───────┬──────────┘
                               ▼
                   Bronze / Silver / Gold
                   and run manifests

       Existing PostgreSQL and its volume are not used.
```

### 5. DAGs included

| DAG | Schedule | Purpose | Initial state |
|---|---|---|---|
| `global_banking_payment_pipeline` | Hourly | Wait for uncommitted Kafka records, run a bounded batch, verify outputs | Paused on creation |
| `global_banking_payment_smoke` | Manual only | Publish one approved synthetic fixture, process one event, verify outputs | Paused on creation |

The scheduled DAG deliberately does **not** publish a fixture. It checks the existing Stage 16 consumer group's committed offset against Kafka high/low watermarks, then waits until uncommitted messages exist. The DAG is paused on creation and must remain paused until upstream source ownership, freshness objectives and operating hours are agreed.

The smoke DAG is manual-only. Trigger it only when intentionally adding another synthetic event to the existing Kafka topic and producing another run in the existing object store. The publish and pipeline tasks have zero automatic retries to avoid duplicate event publication or ambiguous re-consumption after a partial failure.

### 6. DAG task flows

**Scheduled/batch DAG**

```text
preflight
   ↓
ensure_payment_topic
   ↓
wait_for_uncommitted_messages (reschedule sensor)
   ↓
run_bounded_payment_batch
   ↓
verify_latest_pipeline_outputs
```

**Manual smoke DAG**

```text
preflight
   ↓
ensure_payment_topic
   ↓
publish_synthetic_fixture (no retry)
   ↓
run_bounded_payment_batch (no retry)
   ↓
verify_latest_pipeline_outputs
```

### 7. Reliability controls

- Task dependencies prevent downstream work from starting before upstream success.
- Infrastructure preflight has bounded retries with exponential backoff.
- The data-readiness sensor uses reschedule mode, so it does not occupy a LocalExecutor slot while waiting.
- Batch size and idle timeout are validated DAG parameters.
- One active run per DAG and one concurrent task protect the laptop and shared local consumer group.
- Pipeline tasks have no automatic retry because the Stage 16 pipeline is at-least-once, not end-to-end exactly-once. A human reviews a failed run and its Kafka committed offsets/object-store evidence before re-triggering.
- Verification is read-only and can be retried once.
- Catchup is disabled. No historical backfill is launched by this package.

### 8. Backfill boundary

Airflow supports backfills, but the current Stage 16 consumer is a Kafka micro-batch pipeline, not a partition-aware historical processor. It does not yet accept a business-date partition or deterministic replace/merge target. Automatically backfilling this DAG would therefore not reconstruct historical dates safely. `scripts/orchestration/backfill-plan.py` validates a bounded date-window request and prints a **planning-only** result. It never starts an Airflow backfill or writes data. Executable partition backfills are deferred until Stage 23 introduces data-interval-aware source selection and idempotent partition publication.

### 9. Install and operate

The package is an additive repository overlay. Create the Stage 22 feature branch before extracting it.

```bash
# Navigate to the repository.
cd ~/projects/global-banking-data-platform

# Confirm the Stage 22 branch before extracting.
test "$(git branch --show-current)" = "feat/stage-22-orchestration"

# Extract the downloaded archive at the repository root.
unzip -n /path/to/GLOBAL_BANKING_STAGE_22_ORCHESTRATION.zip -d "$PWD"

# Make only the new orchestration shell scripts executable.
chmod +x scripts/orchestration/*.sh scripts/orchestration/backfill-plan.py

# Add the Stage 22 entry to the existing package index.
bash scripts/orchestration/update-package-index.sh
```

Then validate the code before installing Airflow:

```bash
source .venv/bin/activate
python -m unittest discover -s tests -p 'test_stage22_orchestration.py' -v
python -m compileall -q src scripts/orchestration orchestration/airflow/dags tests
for file in scripts/orchestration/*.sh; do bash -n "$file" || exit 1; done
python scripts/orchestration/backfill-plan.py --start-date 2026-12-01 --end-date 2026-12-07
bash scripts/ci/run-local-checks.sh
```

Only after those checks pass:

```bash
bash scripts/orchestration/install-airflow.sh
bash scripts/orchestration/validate-local.sh
bash scripts/orchestration/start-local.sh
```

`start-local.sh` runs in the foreground. Keep that terminal open. The first Airflow startup prints a generated local admin password; do not paste it into chat or commit it. Open `http://127.0.0.1:8080` in the browser. Stop Airflow with `Ctrl+C` in the terminal running `start-local.sh`.

### 10. First orchestration smoke test

1. Start Airflow with `start-local.sh`.
2. In another WSL terminal, activate `.venv` and run `bash scripts/orchestration/trigger-smoke.sh`.
3. Open the Airflow UI and inspect the `global_banking_payment_smoke` DAG graph and task logs.
4. Confirm all tasks succeeded and that the Stage 16 pipeline report contains one valid synthetic event.
5. Do not unpause the hourly DAG yet.

### 11. Paths and data safety

- Airflow virtual environment: `artifacts/stage22/airflow-venv/` (ignored).
- Airflow home, SQLite database, generated password, logs and local config: `artifacts/stage22/airflow-home/` (ignored).
- DAG source: `orchestration/airflow/dags/` (committed).
- Project Python runtime: existing `.venv/` (not modified by Airflow installation).
- Private local configuration: `infra/local/.env` (never printed, staged, bundled or changed).
- Data outputs: existing ignored `artifacts/stage16/` and SeaweedFS objects.

No Airflow connection or variable is pre-populated with a password. The Stage 16 settings loader reads the existing private local environment file at task runtime. Do not add real bank/customer/payment data.

### 12. PostgreSQL, AWS and production boundary

This stage uses SQLite for the local Airflow metadata DB, not the existing `bank-postgres` database. It does not create or alter databases, schemas, roles or tables in `bank-postgres`; it does not touch `bank-postgres-data`. Airflow standalone is not a production deployment. Production requires a separately designed metadata database, secrets backend, authentication/RBAC, remote executor, distributed logs, monitoring, backup/restore, high availability, deployment security review and capacity testing. AWS resources remain disabled; do not run `terraform apply`.

### 13. Acceptance criteria

Stage 22 can be considered complete after:
- Airflow 3.4.1 installs in its separate ignored virtual environment using the Python 3.14 constraints file.
- API server binds to loopback only.
- `airflow standalone` starts and the UI loads locally.
- Both DAGs appear with no import errors and are paused on creation.
- The manual smoke DAG runs successfully using one synthetic event.
- The task graph, parameters, retries, sensor and concurrency controls are verified.
- The hourly DAG remains paused until Stage 23 supplies a data-arrival and partition contract.
- All repository tests and local CI pass.
- No `.env`, Airflow home, Airflow SQLite DB, passwords, logs, local data or Terraform state are staged.

A successful local Airflow run is not evidence of production readiness or production SLA compliance.
