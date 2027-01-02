# Stage 16 Package Index

| Path | Purpose |
|---|---|
| `src/global_banking_pipeline/` | Reusable Python modules for configuration, contract validation, S3 storage and DuckDB transformations |
| `scripts/pipeline/` | Topic preparation, producer, consumer pipeline, verification and demo runner |
| `tests/test_stage16_pipeline.py` | Contract and DuckDB transformation unit tests |
| `requirements-stage-16.txt` | Pinned dependencies compatible with the project Python 3.14 environment |
| `docs/data-pipeline-implementation/` | Implementation architecture, runbooks, controls and interview narrative |
| `docs/data-pipeline-implementation/pipeline-implementation-inventory.csv` | Executable pipeline component and control inventory |
| `docs/diagrams/` | Editable Stage 16 implementation diagrams |
| `docs/adr/0017-payment-event-ingestion-and-medallion-implementation.md` | Architecture Decision Record |
| `docs/roadmap/stage-15-package-index.md` | Preserved Stage 15 package index |
| `docs/roadmap/stage-16-acceptance-criteria.md` | Stage completion criteria |
| `README_STAGE_16.md` | Installation and end-to-end execution guide |

The pipeline uses synthetic payment events only. PostgreSQL schemas and data are not modified. The implementation is a local development proof of concept, not a production bank platform.

## Stage 17 — Version Control

- **Status:** Implementation package prepared; operational acceptance requires PR merge and active GitHub ruleset.
- **Scope:** Branch governance, Conventional Commits, PR templates, CODEOWNERS, `.gitattributes`, local Git hooks, release tags, and repository audit tooling.
- **Key implementation:** `scripts/governance/`, `.githooks/`, `.github/`, `src/global_banking_governance/`, `tests/test_stage17_version_control.py`.
- **Decision record:** `docs/adr/0018-version-control-governance-and-branching-strategy.md`.
- **Scope boundary:** CI/CD automation is Stage 18.

## Stage 18 — CI/CD

- **Status:** Implementation package prepared; operational acceptance requires workflow installation, successful GitHub Actions runs and required-check configuration.
- **Scope:** Pull-request and main-branch CI, Python tests, governance audit, Compose/Terraform validation, dependency vulnerability audit, weekly Dependabot updates and source artifact delivery.
- **Key implementation:** `.github/workflows/ci.yml`, `.github/dependabot.yml`, `scripts/ci/`, `src/global_banking_ci/`, `tests/test_stage18_ci_cd.py`.
- **Decision record:** `docs/adr/0019-ci-cd-github-actions-and-artifact-delivery.md`.
- **Scope boundary:** Formal releases remain Stage 20; deployment remains Stage 21. No AWS resource creation is performed.

## Stage 19 — Automated Testing

- **Status:** Implementation and local validation complete; final sensitive-file review, GitHub PR checks and review remain pending.
- **Scope:** Layered automated tests, synthetic golden payment data, data-quality and financial reconciliation checks, security regression, replay-key tests, optional local service integration and bounded performance evidence.
- **Key implementation:** `tests/test_stage19_*.py`, `data/testing/golden/`, `scripts/testing/`, `docs/testing/`.
- **Decision record:** `docs/adr/0020-automated-testing-strategy.md`.
- **Scope boundary:** Formal release management remains Stage 20; deployment remains Stage 21. Production-scale performance, cloud/DR certification and business UAT approval are not inferred from local tests.

<!-- STAGE_20_RELEASE_MANAGEMENT -->
## Stage 20 — Release Management

- `README_STAGE_20.md` — Stage 20 scope, implementation and safety instructions.
- `docs/release-management/` — release policy, SemVer, lifecycle, manifest, approvals, GitHub Releases, migration/recovery, hotfix, runbooks and audit model.
- `config/release/` — release policy and manifest template.
- `src/global_banking_release/` — SemVer, manifest readiness and read-only release planning controls.
- `scripts/release/manage-release.py` — release-management CLI; does not create tags, publish releases or deploy.
- `tests/test_stage20_release_management.py` — automated release-control tests.

Stage 20 separates release approval/publication from Stage 21 deployment. No production release is created by installing this package.

## Stage 21 — Deploy the Data Platform
- Package: `GLOBAL_BANKING_STAGE_21_DEPLOYMENT.zip`
- Scope: guarded local deployment, service verification, synthetic pipeline smoke test, deployment evidence and promotion controls.
- AWS resources remain disabled; PostgreSQL and existing persistent volumes are protected.

## Stage 22 — Implement Workflow Orchestration
- Package: `GLOBAL_BANKING_STAGE_22_ORCHESTRATION.zip`
- Scope: Apache Airflow 3.4.1 local orchestration, TaskFlow DAGs, data-readiness sensor, bounded retries/parameters, deployment scripts and backfill planning boundary.
- Uses a separate ignored Airflow venv and local SQLite metadata; AWS remains disabled.

## Stage 23 — Data Readiness and Controlled Pipeline Execution
- Package: `GLOBAL_BANKING_STAGE_23_DATA_READINESS.zip`
- Scope: readiness evidence contract, UTC interval validation, source-watermark completeness, Kafka partition/offset evidence validation, policy-driven freshness gates and offline evaluation.
- Execution and publication remain disabled until thresholds, business-date semantics, partition-aware consumption and idempotent publication are approved and tested.

### Stage 23.2.1 — Kafka event-time and interval planning
- Package: `GLOBAL_BANKING_STAGE_23_2_1_EVENT_TIME_KAFKA_PLANNER.zip`
- Scope: explicit UTC `occurred_at` to Kafka CreateTime publishing, a synthetic-only Stage 23 topic, and read-only timestamp/offset candidate planning.
- Candidate offsets are advisory only; event-time completeness, source watermark and execution authorization remain disabled.

### Stage 23.3 — UTC event-date partition selection
- Scope: pure UTC event-time interval splitting, deterministic `event_date=YYYY-MM-DD` technical partition selection, a JSON Schema, offline CLI, tests, and design documentation.
- Boundary: planning only. Execution and publication remain disabled; UTC event dates are not approved banking business dates.

### Stage 23.4 — Dry-run plan and approval record
- `config/data-readiness/readiness-policy-stage23-synthetic.json` — isolated Stage 23 synthetic draft policy; Stage 16 policy remains unchanged.
- `src/global_banking_readiness/dry_run.py` and `scripts/readiness/build-stage23-dry-run.py` — offline evidence composition, source/interval binding, input fingerprints and dry-run decisions.
- `schemas/stage23-dry-run-record.schema.json` — strict Draft 2020-12 output contract for nested readiness, Kafka candidate and UTC partition structures, with non-authorization, pending-approval and zero-side-effect constraints.
- `tests/test_stage23_dry_run.py` — source isolation, mandatory offset alignment, strict JSON type comparison, nested-schema validation, tamper detection, approval-gate and safety regression tests.
- `examples/stage23-dry-run/` — illustrative synthetic inputs, historical snapshots and the canonical final dry-run report.
- `docs/data-readiness/14-stage23-dry-run-and-approval-record.md` — design, decision semantics, strict validation, approval boundary and operational safety.
- `scripts/readiness/update-stage23-4-package-index.sh` — idempotent package-index updater.
- Boundary: offline evidence composition only. Human approval remains pending; no Kafka records are consumed, no offsets are modified, no objects are published and no pipeline is executed.
