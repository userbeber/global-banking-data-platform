# STAGE 19 — AUTOMATED TESTING

## 1. Purpose

Stage 19 turns the platform's existing tests into a layered, evidence-based testing strategy. The central rule is: **a successful pipeline run is not proof that the produced banking data is correct.** Tests must challenge the business result, data integrity, interfaces, security boundaries and failure behavior.

This package is adapted to the actual Global Banking Group repository. It tests the current payment-event slice (JSON Schema → synthetic payment events → DuckDB Silver/Gold) and adds guarded, optional tests against the existing Redpanda and SeaweedFS local services.

## 2. What this stage adds

- A deterministic synthetic golden dataset and expected currency aggregates.
- Additional automated tests for payment totals, duplicate event IDs, negative/invalid amounts, contract validity, replay-safe source keys and secret redaction.
- A safety patch to reject duplicate payment event IDs and negative normalized amounts before Gold publication.
- A safety patch to prevent local object-store credentials appearing in `repr(Settings)`.
- A dedicated Stage 19 test runner, a separately confirmed local-service integration runner and a bounded DuckDB transform benchmark.
- Testing strategy, traceability, test-data, security, reliability, UAT and production-readiness documentation.

The existing Stage 18 workflow automatically discovers `tests/test_stage19_*.py` using `python -m unittest discover -s tests -v`. The workflow and the three required GitHub status-check names do not need to change.

## 3. Test scope and limitations

| Test capability | Stage 19 treatment |
|---|---|
| Unit and transformation tests | Automated locally and in CI |
| Contract/schema tests | Reuse the existing JSON Schema validator and fixtures; extend with the golden records |
| Data-quality and reconciliation tests | Automated for required values, duplicate IDs and currency totals |
| Security tests | Automated for credential representation, ignored `.env`, and protected source paths |
| Replay/idempotency controls | Test deterministic Kafka source-coordinate keys and duplicate event rejection |
| Local service integration | Optional; requires explicit confirmation because it writes synthetic Kafka/S3-compatible data |
| End-to-end pipeline demonstration | Uses the existing Stage 16 demo, behind the explicit confirmation gate |
| Performance | Optional bounded local DuckDB benchmark; results describe this laptop run only |
| User Acceptance Testing (UAT) | Supplies a test-case and sign-off template; no business owner approval is fabricated |
| Production-scale, cloud, DR certification | Not claimed or performed in this local proof of concept |

The current application uses `unittest`, `jsonschema`, DuckDB, Redpanda-compatible Kafka and SeaweedFS S3-compatible object storage. This stage does not add Spark, Airflow, Kubernetes or AWS services that are not yet implemented in this repository.

## 4. Safety boundary

- Use only the synthetic fixtures included in the repository.
- Never place real customer, account, card, payment, identity or transaction data in the test suite.
- Never print or copy `infra/local/.env`; the tests use fake marker credentials in a temporary directory.
- The ordinary Stage 19 test command is offline with respect to Docker services and AWS.
- The optional service-integration runner requires `STAGE19_CONFIRM_LOCAL_DATA_WRITES=YES`; it writes synthetic records to the existing Redpanda/SeaweedFS services and creates ignored run artifacts.
- It does not start, stop, remove or recreate containers or volumes. It does not connect to or modify `bank-postgres` or `bank-postgres-data`.
- No Terraform plan/apply, AWS deployment, real payment, account block or regulatory submission is performed.

## 5. Prepare the repository

Start from the clean, synchronized `main` branch. Do not work directly on `main`.

```bash
# Navigate to the project repository.
cd ~/projects/global-banking-data-platform

# Confirm the repository is clean before changing branches.
git status --short --branch

# Synchronize the protected main branch.
git switch main
git pull --ff-only origin main

# Create the Stage 19 feature branch using the approved repository helper.
bash scripts/governance/new-work-branch.sh feat/stage-19-testing
```

The branch helper verifies that `main` is clean and current before creating the feature branch.

## 6. Find and extract the package

Download `GLOBAL_BANKING_STAGE_19_AUTOMATED_TESTING.zip` to Windows Downloads. In Ubuntu/WSL2:

```bash
# Locate the package on the mounted Windows filesystem.
find /mnt/c/Users -type f -name 'GLOBAL_BANKING_STAGE_19_AUTOMATED_TESTING.zip' -print 2>/dev/null
```

Set `PACKAGE_PATH` to the exact path printed by your terminal. Do not guess the Windows user folder.

```bash
# Replace this example with the exact path returned by find.
PACKAGE_PATH='/mnt/c/Users/<your-windows-user>/Downloads/GLOBAL_BANKING_STAGE_19_AUTOMATED_TESTING.zip'

# Inspect the archive before extracting it.
unzip -l "$PACKAGE_PATH"

# Extract only new files into the repository root; never overwrite existing files.
unzip -n "$PACKAGE_PATH" -d "$PWD"
```

If `unzip -n` reports existing paths, stop and inspect those paths. Do not force an overwrite.

## 7. Apply the two reviewed safety patches

The package includes an idempotent patch helper. It checks the exact expected source anchors before writing either file, and stops if the source differs from the version this package was built for.

```bash
# Apply the payment-data integrity and settings-secret redaction patches.
python scripts/testing/apply-stage19-patches.py

# Review the exact production-code changes before proceeding.
git diff -- src/global_banking_pipeline/transform.py src/global_banking_pipeline/settings.py

# Check for whitespace errors.
git diff --check
```

The transformation patch rejects negative normalized amounts and duplicate `event_id` values before Gold aggregation. The settings patch marks the S3 access and secret keys as excluded from the dataclass representation; the values remain available to the application at runtime.

## 8. Add the package index and run Stage 19 tests

```bash
# Add the Stage 19 index entry exactly once.
bash scripts/testing/update-package-index.sh

# Run the focused Stage 19 suite.
bash scripts/testing/run-stage19-tests.sh
```

The focused test runner is offline and does not start services. It executes only the Stage 19 test modules and compiles project code.

## 9. Run the complete CI-equivalent checks

```bash
# Run all tests from Stages 12 and 16–19 plus existing governance and infrastructure checks.
bash scripts/ci/run-local-checks.sh
```

The existing `Python tests` GitHub Actions job will also discover the new Stage 19 test modules automatically. Keep the required status checks exactly as they are: `Python tests`, `Infrastructure validation`, and `Dependency audit`.

## 10. Optional service integration and performance exercises

The service integration command writes synthetic records to the existing local Redpanda topic and SeaweedFS bucket, and writes ignored run evidence. It is not required for the offline test suite. Review the script first, confirm that the expected local services are already running, and execute only when you intend those synthetic writes:

```bash
# Explicitly authorize the bounded synthetic write exercise.
STAGE19_CONFIRM_LOCAL_DATA_WRITES=YES bash scripts/testing/run-local-service-integration.sh
```

The local benchmark is also optional. It uses temporary output directories, runs no cloud calls and enforces no production throughput claim:

```bash
# Benchmark 5,000 synthetic payment rows over three local repetitions.
python scripts/testing/benchmark-payment-transform.py --rows 5000 --repetitions 3
```

Use a small workload first. Do not increase rows or repetitions if the laptop becomes memory constrained.

## 11. Review and publish through the existing Git workflow

Do not commit or push until the actual local output has been reviewed.

```bash
# Review all changed and new files.
git status --short --branch

# Inspect the Stage 19 change summary.
git diff --stat

# Verify whitespace in tracked and staged changes.
git diff --check
git diff --cached --check
```

Stage only the intended Stage 19 files and the two explicitly patched source files. Review the staged diff carefully. Then commit with a Conventional Commit subject, push the feature branch, open a PR against `main`, and let the existing Stage 18 required checks validate the expanded suite. Do not push directly to `main`.

## 12. Definition of done

Stage 19 is accepted only when the offline Stage 19 suite passes, the full local CI-equivalent suite passes, the new negative tests prove invalid financial records are rejected before Gold output, no secrets or generated data are staged, and the PR passes the existing required GitHub checks. Optional service-backed integration, performance measurements and UAT evidence must be reported separately; they are not inferred from unit-test success.

The repository remains a local educational proof of concept. A green local suite is evidence for the tested code paths and fixtures, not a production certification or proof of performance at the bank's architectural target volume.

## 13. Actual execution evidence — 31 December 2026

### Automated tests and local validation

- Focused Stage 19 tests: 20 passed.
- Complete project test suite: 57 passed, 0 failed.
- Official local CI validation: passed.
- Stage 17 version-control governance audit: passed.
- Terraform configuration validation: passed.
- Dependency audit: no known vulnerabilities found.
- Python compilation and Git whitespace checks: passed.

### Optional local service integration

The guarded integration exercise successfully processed one synthetic
payment event through the existing local services:

`Synthetic event → Redpanda → Bronze → DuckDB Silver → DuckDB Gold → manifest`

Observed result:

- Kafka topic: `global-banking.payment.events.v1`.
- Published and consumed messages: 1.
- Valid events: 1.
- Quarantined messages: 0.
- Duplicate events skipped: 0.
- Bronze objects verified: 1.
- Silver Parquet rows verified: 1.
- Gold Parquet rows verified: 1.
- S3-compatible manifest verified.
- Integration result: PASS.

The original Stage 16 `latest-run.json` pointer was restored and
verified against its backup after the integration exercise.

### Performance evidence

The bounded 5,000-row, three-repetition DuckDB benchmark completed.
Its measurements and limitations are documented in
`docs/testing/08-performance-and-scalability-benchmarking.md`.

### Remaining acceptance work

GitHub pull-request checks, final staged-file and sensitive-data
review, and business-owner UAT approval remain outstanding.

These local results do not certify AWS production behavior, bank-scale
performance, regulatory compliance, disaster recovery or production
readiness.
