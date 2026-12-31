# GLOBAL BANKING GROUP — STAGE 21
## Deploy the Data Platform

### 1. Purpose and deployment boundary

Stage 21 turns the Stage 15 infrastructure and Stage 16 payment-event pipeline into a repeatable local deployment, with deployment evidence and explicit recovery controls.

This package implements a **local development deployment** on Ubuntu WSL2:
- SeaweedFS object storage (`gbg-seaweedfs`) using the existing `gbg-seaweedfs-data` volume.
- Redpanda streaming (`gbg-redpanda`) using the existing `gbg-redpanda-data` volume.
- The existing Python pipeline from Stage 16, executed on the WSL host in the existing `.venv`.
- Preflight, health verification, smoke-test and safe stop scripts.
- Deployment-manifest validation and documented promotion controls.

This is not a production deployment. The AWS Terraform directory remains reference/validation-only. This package does not enable AWS resources, run `terraform apply`, publish a release, or deploy to a cloud account.

### 2. Safety invariants

The local deploy scripts are intentionally narrow:
- They target only Compose services `seaweedfs` and `redpanda`.
- They use `docker compose up -d --no-recreate`; an existing managed container is not recreated.
- They require the existing named volumes `gbg-seaweedfs-data` and `gbg-redpanda-data` to exist before deployment.
- If an existing named container has unexpected Compose ownership or a different data-volume mount, deployment stops for manual investigation.
- They never run `docker compose down`, `docker volume rm`, `docker system prune`, or database migrations.
- They do not target `bank-postgres` or `bank-postgres-data`.
- They do not read, print, stage or modify the private `infra/local/.env` values. They only check that the file exists and is owner-readable/private.
- The pipeline smoke test uses the committed synthetic payment-event fixture. It does not write to PostgreSQL.

Never add real bank, customer, account, card or payment data to this learning environment.

### 3. Package contents

| Area | Files |
|---|---|
| Deployment policy | `config/deployment/deployment-policy.json` |
| Environment profile | `config/deployment/environments/local.json` |
| Deployment evidence | `config/deployment/deployment-manifest.template.json` |
| Operating procedures | `docs/deployment/` |
| Architecture decisions | `docs/adr/0022-local-deployment-and-promotion.md` |
| Diagrams | `docs/diagrams/stage-21-*.mmd` |
| Local operations | `scripts/deployment/` |
| Manifest validation | `src/global_banking_deployment/`, `scripts/deployment/validate-manifest.py` |
| Automated tests | `tests/test_stage21_deployment.py` |

### 4. Install the package into the feature branch

Create and verify the Stage 21 branch first, using the commands supplied in the conversation. Then extract this ZIP into the repository root. The archive contains repository-relative paths and is designed as an additive overlay.

From Ubuntu WSL2:

```bash
# Navigate to the repository root.
cd ~/projects/global-banking-data-platform

# Locate the downloaded Stage 21 archive on the mounted Windows drive.
PACKAGE_PATH="$(find /mnt/c/Users -type f -name 'GLOBAL_BANKING_STAGE_21_DEPLOYMENT.zip' -print -quit 2>/dev/null)"

# Stop if the archive cannot be located.
if [ -z "$PACKAGE_PATH" ]; then
    echo "ERROR: Stage 21 ZIP not found in Windows user Downloads folders."
    exit 1
fi

# Extract the additive Stage 21 files into the repository root.
unzip -o "$PACKAGE_PATH" -d "$PWD"

# Ensure the new deployment scripts are executable.
chmod +x scripts/deployment/*.sh scripts/deployment/validate-manifest.py

# Add the Stage 21 entry to the existing package index.
bash scripts/deployment/update-package-index.sh

# Review the exact files introduced by this package.
git status --short
```

Do not extract the archive into `infra/local/`. Extract it only at the repository root.

### 5. Validate before deploying

```bash
# Navigate to the project root.
cd ~/projects/global-banking-data-platform

# Activate the existing virtual environment.
source .venv/bin/activate

# Run the Stage 21 manifest-policy tests.
python -m unittest discover -s tests -p 'test_stage21_deployment.py' -v

# Run the complete project test suite.
python -m unittest discover -s tests -v

# Compile the Stage 21 Python code.
python -m compileall -q src/global_banking_deployment scripts/deployment/validate-manifest.py

# Check Bash syntax without starting or stopping services.
for script in scripts/deployment/*.sh; do bash -n "$script" || exit 1; done

# Validate the local deployment Compose configuration without changing containers.
cd infra/local
docker compose --profile storage --profile streaming config --quiet
cd ../..

# Run the complete local CI checks.
bash scripts/ci/run-local-checks.sh
```

The complete test count will increase by the Stage 21 test cases. The local CI result should end with `STAGE 18 LOCAL CI CHECKS: PASS` (the historical label belongs to the existing runner; it validates the current full local CI set).

### 6. Deploy the local infrastructure

Only after reviewing the preflight and validation results:

```bash
# Navigate to the repository root.
cd ~/projects/global-banking-data-platform

# Run the guarded local deployment.
bash scripts/deployment/deploy-local.sh

# Verify that the two services are healthy and using the expected volumes.
bash scripts/deployment/verify-local.sh
```

The deploy script will refuse to proceed if `.env` is missing or has group/other permissions, Docker is unavailable, the Stage 15 Compose profiles are invalid, the expected persistent volumes are missing, or an existing named container has unexpected ownership/mounts.

The deployment command does not automatically publish an event or execute a data pipeline.

### 7. Deploy and smoke-test the pipeline application

The project currently runs its Python pipeline as a host process, not as a long-running application container. The smoke test is an explicit operator action:

```bash
# Navigate to the project root.
cd ~/projects/global-banking-data-platform

# Activate the existing virtual environment.
source .venv/bin/activate

# Run the bounded Stage 16 synthetic end-to-end pipeline demonstration.
bash scripts/deployment/smoke-test-local.sh
```

This invokes the existing Stage 16 demo. It publishes the synthetic contract fixture to Redpanda and writes new Bronze/Silver/Gold and run-manifest objects to the existing local object store. It also creates local run artifacts under the ignored `artifacts/` directory. It does not modify PostgreSQL. Repeated runs create additional synthetic run evidence; they do not clean previous output.

### 8. Deployment manifest

`config/deployment/deployment-manifest.template.json` is a template, not a completed deployment receipt. Replace every `REPLACE_...` value before validating a copied manifest.

```bash
# Validate a completed deployment evidence file.
python scripts/deployment/validate-manifest.py path/to/deployment-manifest.json
```

The validator requires a full Git commit SHA, UTC timestamp, explicit environment/target, validation statuses, and a rollback strategy. For staging/production, it additionally requires a SHA-256 artifact digest and independent approved release/operations approvals. It rejects sensitive credential-like fields and manifests claiming that PostgreSQL or named volumes were modified by the local deployment.

### 9. Safe rollback / stop

A local stop is deliberately not a data rollback. It stops only the two Stage 15 services and preserves their containers and named volumes:

```bash
# Stop only the Stage 21 local infrastructure after explicit confirmation.
bash scripts/deployment/rollback-local.sh --confirm-stop-local-services
```

The script does not remove containers, networks or volumes. It does not delete any object-store data or Kafka topics. To resume, run `deploy-local.sh` again and then `verify-local.sh`.

Never use `docker compose down -v` or remove `gbg-seaweedfs-data`, `gbg-redpanda-data` or `bank-postgres-data` during this project.

### 10. Promotion model: local → development → staging → production

| Environment | Deployment mechanism | Minimum gate |
|---|---|---|
| Local | Docker Compose + host `.venv` | Tests, config validation, service health, synthetic smoke test |
| Development | Approved isolated cloud account or dedicated shared sandbox | Immutable artifact, environment config, IAM/network review, smoke tests |
| Staging | Production-like isolated environment | Approved Stage 20 release manifest, artifact digest, data/security approvals, operational sign-off |
| Production | Controlled deployment through approved CI/CD and workload identity | Formal release, two-person approvals, change ticket, canary/health gates, rollback readiness |

Only the local target is executable in this package. Development, staging and production are deployment designs, not enabled environments.

### 11. AWS boundary

The existing `infra/terraform/aws-reference/` remains disabled by default. Do not change `enable_aws_resources` to `true`; do not run `terraform apply`. A real AWS deployment requires a separately approved account, region, budget, network design, IAM model, encryption/key policy, state backend, observability, backup/DR and change authorization. Those are not supplied by this local exercise.

### 12. Stage 21 acceptance criteria

Stage 21 is complete when:
- The package is reviewed and merged through the established feature-branch / pull-request process.
- Stage 21 tests and all prior tests pass.
- Full local CI passes.
- `deploy-local.sh` completes without recreating existing managed containers or changing data volumes.
- `verify-local.sh` reports Redpanda and SeaweedFS healthy and verifies the expected named-volume mounts.
- The synthetic pipeline smoke test passes and verifies its outputs.
- The deployment record is completed and validated.
- Git confirms no secrets, `.env`, generated artifacts, Terraform state or local data were staged.

A green local deployment is not evidence of production readiness, high availability, disaster recovery or regulatory compliance.
