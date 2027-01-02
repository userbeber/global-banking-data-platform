# GLOBAL BANKING GROUP — STAGE 23
## Data Readiness and Controlled Pipeline Execution

- **Package:** `GLOBAL_BANKING_STAGE_23_DATA_READINESS.zip`
- **Target repository:** `userbeber/global-banking-data-platform`
- **Target base:** current `main` after Stage 22 merge (`d01befe` or a later synchronized main)
- **Implementation branch:** `feat/stage-23-data-readiness`
- **Package type:** additive repository overlay / Stage 23.1 foundation

## 1. Objective

Stage 22 added Apache Airflow orchestration. Stage 23 adds evidence-driven readiness and controlled-execution foundations so a pipeline does not confuse a clock schedule or a non-zero Kafka backlog with complete, fresh and authorized data.

This ZIP contains the Stage 23.1 readiness-evidence contract, draft policy, offline evaluator, tests, architecture decision, diagrams, operational guidance and acceptance criteria. It is the first increment of Stage 23, not a claim that all Stage 23 execution functionality is already implemented.

## 2. Critical safety boundary

This package is intentionally non-executing:

- The evaluator reads supplied JSON policy/evidence files only.
- It does not connect to Kafka, consume or publish messages, or change offsets.
- It does not connect to SeaweedFS/S3 or PostgreSQL.
- It does not trigger Airflow or unpause either DAG.
- `execution.authorized` is always `false` in evaluator output.
- The checked-in policy is `draft`; freshness and allowed-lateness thresholds are intentionally `null` until their owners approve them.
- The sample evidence is illustrative synthetic metadata, not live cluster evidence.

Keep `global_banking_payment_pipeline` and `global_banking_payment_smoke` paused. Do not run a backfill, reset offsets, publish a fixture, remove containers/volumes, or run `terraform apply` during package installation.

## 3. Stage 22 baseline and architecture fit

The package is designed around the merged repository:

- Payment topic: `global-banking.payment.events.v1`.
- Source event-time field: `occurred_at` from `payment-event-v1`.
- Existing consumer group: `global-banking-stage16-payment-pipeline`.
- Existing readiness helper: `scripts/orchestration/check-topic-backlog.py` (backlog and offsets only; not a completeness watermark).
- Existing processor: `scripts/pipeline/run_payment_pipeline.py` (bounded next-record consumption; not yet interval-bound).
- Existing Silver/Gold objects are run-scoped, not deterministic business-date partitions.

A Kafka high watermark is an offset boundary, not an event-time completeness watermark. A backlog count does not prove an interval is complete. Stage 23 must obtain an authoritative source watermark and implement explicit interval-aware consumption before execution can be authorized.

## 4. Contents

- `src/global_banking_readiness/policy.py` — pure UTC, interval, completeness, freshness, partition and offset evidence evaluator.
- `scripts/readiness/evaluate-readiness.py` — offline command-line evaluator.
- `config/data-readiness/readiness-policy.json` — draft policy; thresholds deliberately unapproved.
- `config/data-readiness/environments/local.json` — synthetic-only local profile; execution disabled.
- `schemas/readiness-evidence.schema.json` — JSON Schema for the evidence envelope.
- `examples/readiness-evidence.sample.json` — illustrative synthetic evidence.
- `tests/test_stage23_data_readiness.py` — policy unit tests.
- `docs/adr/0024-data-readiness-and-controlled-execution.md` — proposed architecture decision.
- `docs/data-readiness/` — design and operational documentation.
- `docs/diagrams/` — Mermaid diagrams.
- `docs/roadmap/stage-23-acceptance-criteria.md` — Stage 23 acceptance gates.
- `scripts/readiness/update-package-index.sh` — idempotent package-index updater.

## 5. Prerequisites

- Stage 22 is merged into `main`.
- Current branch is clean and synchronized with `origin/main`.
- The existing project `.venv` is available.
- Airflow is stopped; both DAGs remain paused.
- Do not source `scripts/orchestration/airflow-env.sh` into the project CI shell. Airflow uses its separate virtual environment.

## 6. Installation on the feature branch

First complete the read-only Stage 23.0 baseline checks given in the conversation. Do not extract onto `main`.

```bash
# Navigate to the repository.
cd ~/projects/global-banking-data-platform

# Confirm main is the starting point and has no local changes.
git switch main
git fetch origin --prune
git pull --ff-only origin main
git status --short --branch

# Create the Stage 23 feature branch.
bash scripts/governance/new-work-branch.sh feat/stage-23-data-readiness
```

If the repository's branch helper requires a different documented invocation, inspect `bash scripts/governance/new-work-branch.sh --help` or its usage text; do not bypass the repository branch policy.

Extract the ZIP at the repository root using a path to the downloaded file:

```bash
unzip -n /path/to/GLOBAL_BANKING_STAGE_23_DATA_READINESS.zip -d "$PWD"
chmod +x scripts/readiness/*.sh scripts/readiness/*.py
bash scripts/readiness/update-package-index.sh
```

The archive has no `.env`, credentials, virtual environments, Airflow home, databases, local artifacts or generated banking data.

## 7. Validate the foundation

```bash
# Use only the main project virtual environment.
source .venv/bin/activate

# Run focused Stage 23 tests.
python -m unittest discover -s tests -p 'test_stage23_data_readiness.py' -v

# Compile the new Python package and script.
python -m compileall -q src/global_banking_readiness scripts/readiness tests/test_stage23_data_readiness.py

# Check shell syntax.
for file in scripts/readiness/*.sh; do bash -n "$file" || exit 1; done

echo "STAGE 23.1 READINESS FOUNDATION: PASS"
```

Run the offline example evaluator:

```bash
python scripts/readiness/evaluate-readiness.py \
  --policy config/data-readiness/readiness-policy.json \
  --evidence examples/readiness-evidence.sample.json
```

The sample is expected to return `POLICY_INCOMPLETE` with exit code 2, because the checked-in policy is deliberately draft and its thresholds are unapproved. This is a safe, intentional result—not a failed installation. The output must report `execution_authorized: false` and zero side effects.

## 8. Required next implementation increments

1. Agree the source watermark contract and name the source/data-product owners.
2. Approve freshness and allowed-lateness thresholds, empty-interval behavior, and escalation route.
3. Define the formal banking business date only after timezone, calendar, cutoff and correction rules are approved. Until then, UTC `occurred_at` is only a technical timestamp.
4. Add a read-only Kafka `offsets_for_times` planner with per-partition retention and consumer-offset evidence.
5. Implement interval-aware processing that consumes only the planned per-partition offset range.
6. Design deterministic Silver/Gold partition keys and a recoverable staged-publication/manifest protocol.
7. Add explicit authorization and run locking; keep DAGs paused until end-to-end failure and recovery tests pass.
8. Execute one controlled synthetic interval only after all gates are approved.

## 9. Acceptance and scope

The Stage 23 acceptance checklist is in `docs/roadmap/stage-23-acceptance-criteria.md`. Passing this foundation package does not complete Stage 23. It establishes a tested policy boundary for subsequent implementation. It does not prove production readiness, a banking business-date contract, exactly-once processing, or a production SLA.

## Stage 23.4 — Dry-run plan and approval record

Stage 23.4 combines supplied readiness evidence, a read-only Kafka interval
candidate plan and a UTC event-date partition plan into one fingerprinted
dry-run record.

The dedicated policy, `config/data-readiness/readiness-policy-stage23-synthetic.json`,
is separate from the original Stage 16 policy and remains `draft`. Freshness
and allowed-lateness thresholds, owners and approvals must be resolved by
the responsible business and source owners. Do not invent them.

The builder is offline. It does not connect to Kafka, PostgreSQL,
SeaweedFS/S3 or Airflow. Files in `examples/stage23-dry-run/` are illustrative
synthetic evidence, not live Kafka metadata or an authoritative watermark.

Run from the repository root with the project virtual environment active:

    python scripts/readiness/build-stage23-dry-run.py --readiness-evidence examples/stage23-dry-run/readiness-evidence.synthetic.json --kafka-candidate-plan examples/stage23-dry-run/kafka-candidate-plan.synthetic.json --partition-plan examples/stage23-dry-run/event-date-partition-plan.synthetic.json --generated-at-utc "2027-01-02T14:30:00Z" --output examples/stage23-dry-run/dry-run-record.example.json

The output file is created exclusively and is never overwritten. Select a
new output filename for later runs.

Decision meanings:
- `BLOCKED`: source, interval, offset or safety evidence is inconsistent.
- `POLICY_INCOMPLETE`: evidence is consistent, but policy status, thresholds,
  owners or approvals remain incomplete.
- `READY_FOR_APPROVAL`: configured readiness checks passed and the record
  may be submitted for human review. It is not an execution permit.

Every record keeps approval `PENDING`, `execution_authorized=false` and
`execution_enabled=false`. Kafka timestamp lookups remain candidate offsets;
they do not prove event-time completeness. UTC event-date partitions are
not approved banking business dates.

The builder enforces committed-offset alignment as a mandatory Stage 23
control; a supplied policy cannot disable it. Candidate and partition plans
are independently reconstructed and compared using strict JSON types.
The Draft 2020-12 output schema validates the nested readiness, Kafka
candidate-partition and UTC event-date partition structures, including
zero-side-effect and non-authorization constraints.

Keep both Airflow DAGs paused. Do not consume records, commit offsets,
publish objects, enable execution or alter persistent resources in Stage 23.4.
