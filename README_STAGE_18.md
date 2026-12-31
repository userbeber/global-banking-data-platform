# STEP 18 — CI/CD: CONTINUOUS INTEGRATION AND CONTINUOUS DELIVERY

## 1. Purpose

Stage 18 introduces automated, repeatable quality gates for the Global Banking Group enterprise data platform. Pull requests targeting `main` and updates to `main` run the same core validation suite. A successful update to `main` also produces a versioned source-delivery artifact with a SHA-256 checksum.

This package implements a local-first, no-paid-cloud CI/CD path. It does not deploy to AWS, run `terraform apply`, create a cloud resource, publish a production container image or modify PostgreSQL data.

## 2. Repository-specific implementation

The package matches the repository after Stage 17:

- Python dependencies: `requirements-stage-16.txt`.
- Unit tests: `tests/` (Stage 12 contracts, Stage 16 pipeline, Stage 17 governance and Stage 18 artifact-safety tests).
- Governance audit: `scripts/governance/audit-version-control.sh`.
- Local Compose file: `infra/local/compose.yaml`.
- AWS Terraform reference: `infra/terraform/aws-reference/`.
- Python: CPython 3.14.
- Terraform: 1.17.3.

The AWS Terraform reference has `enable_aws_resources = false` by default. CI initializes the provider with `-backend=false` and runs `terraform validate`; it does not plan or apply infrastructure.

## 3. Included files

| Path | Purpose |
|---|---|
| `.github/workflows/ci.yml` | PR CI, main-branch CI, weekly checks and gated delivery artifact job |
| `.github/dependabot.yml` | Weekly Python and GitHub Actions update proposals |
| `src/global_banking_ci/` | Delivery artifact path safety and manifest helpers |
| `scripts/ci/build-delivery-artifact.sh` | Builds source ZIP, embedded manifest and SHA-256 sidecar from clean `main` |
| `scripts/ci/run-local-checks.sh` | Runs CI checks in Ubuntu/WSL2 |
| `scripts/ci/update-package-index.sh` | Adds the Stage 18 entry to `PACKAGE_INDEX.md` once |
| `tests/test_stage18_ci_cd.py` | Tests delivery-artifact safety and manifest rules |
| `docs/adr/0019-ci-cd-github-actions-and-artifact-delivery.md` | Architecture Decision Record |
| `docs/ci-cd/` | Architecture, security, delivery, branch rules, operations and interview narrative |
| `docs/diagrams/` | Editable Mermaid diagrams |
| `docs/roadmap/` | Acceptance criteria and package-index entry |

All ZIP paths are repository-relative. Extract the package at the repository root, not into a new subfolder.

## 4. Workflow behavior

### Pull request to `main`

GitHub Actions runs three independent quality gates:

1. **CI / Python tests** — installs pinned requirements, runs the complete `unittest` suite, compiles Python modules/scripts, runs the Stage 17 governance audit and checks whitespace.
2. **CI / Infrastructure validation** — checks Compose configuration, Terraform formatting, provider initialization and Terraform validation.
3. **CI / Dependency audit** — runs `pip-audit` against the pinned requirements and fails when known dependency vulnerabilities are reported.

The workflow uses read-only repository permissions and immutable action commit references. It requires no GitHub repository secrets or AWS credentials.

### Push to `main`

The same three gates run after a merge. Only after all three pass does the `Delivery artifact` job build and upload a source ZIP, build manifest and checksum. The GitHub Actions artifact is retained for 14 days.

### Weekly scheduled run

A scheduled run checks tests, infrastructure configuration and dependency advisories. It does not publish an artifact.

## 5. Prepare the local repository

Open Ubuntu/WSL2 and synchronize `main`:

```bash
# Navigate to the repository.
cd ~/projects/global-banking-data-platform

# Confirm main is current and the working tree is clean.
git switch main
git pull --ff-only origin main
git status --short --branch
```

Create a feature branch with the Stage 17 helper:

```bash
# Create the Stage 18 branch from synchronized main.
bash scripts/governance/new-work-branch.sh feat/stage-18-ci-cd
```

## 6. Find and extract the package

After downloading `GLOBAL_BANKING_STAGE_18_CI_CD.zip`, find it in the Windows-mounted folders:

```bash
# Locate the downloaded Stage 18 ZIP package.
find /mnt/c/Users -type f -name 'GLOBAL_BANKING_STAGE_18_CI_CD.zip' -print 2>/dev/null
```

Set `PACKAGE_PATH` to the exact path returned by `find`, then inspect and extract without overwriting existing repository files:

```bash
# Replace this placeholder with the exact path returned by find.
PACKAGE_PATH='/mnt/c/Users/<your-windows-user>/Downloads/GLOBAL_BANKING_STAGE_18_CI_CD.zip'

# Inspect the archive before extraction.
unzip -l "$PACKAGE_PATH"

# Extract only new files; do not overwrite existing repository files.
unzip -n "$PACKAGE_PATH" -d "$PWD"
```

If `unzip -n` reports an existing path, stop and inspect the conflict. Do not force overwrite repository files.

## 7. Update the package index and inspect changes

```bash
# Append the Stage 18 package-index entry exactly once.
bash scripts/ci/update-package-index.sh

# Confirm key Stage 18 files exist.
test -f .github/workflows/ci.yml
test -f .github/dependabot.yml
test -f scripts/ci/build-delivery-artifact.sh
test -f scripts/ci/run-local-checks.sh
test -f tests/test_stage18_ci_cd.py

# Make the new shell scripts executable.
chmod +x scripts/ci/*.sh

# Inspect the full change set before running tests.
git status --short --branch
git diff --check
```

## 8. Run local CI checks

Run the complete local equivalent:

```bash
# Run tests, compilation, governance, Compose, Terraform and dependency audit checks.
bash scripts/ci/run-local-checks.sh
```

The script installs pinned application requirements and `pip-audit==2.10.1` if needed. Terraform initialization downloads the AWS provider plugin, but `-backend=false` is used and no AWS resources are created. Compose is validated only; services are not started or recreated.

Stage 17 finished with 29 tests. Stage 18 adds 8 artifact-safety tests, so 37 tests are expected after extraction. Treat actual test output as authoritative.

## 9. Pull request and commit workflow

Do not commit or push until the complete local validation output has been reviewed. Then stage only the intended Stage 18 files and the package-index change, inspect the staged diff and commit with Conventional Commits, for example:

```text
feat(ci): add automated quality gates and source delivery
```

Push `feat/stage-18-ci-cd` and open a pull request targeting `main`. Preserve the existing Stage 17 ruleset requirements.

## 10. Configure required CI checks in GitHub

The three CI job checks must first run successfully on a pull request so GitHub can offer them in the ruleset status-check selector.

Open **Settings → Rules → Rulesets → main-branch-governance** and add these exact required status checks:

- `CI / Python tests`
- `CI / Infrastructure validation`
- `CI / Dependency audit`

Keep the existing PR requirement, linear-history requirement, force-push protection, deletion protection and conversation resolution. Keep the solo-maintainer approval policy unless the ownership model changes. Do not require `CI / Delivery artifact`: that job is skipped on PRs and runs only after a successful push to `main`.

## 11. GitHub Actions and Dependabot settings

Confirm Actions are enabled under **Settings → Actions → General**. Keep `GITHUB_TOKEN` permissions read-only. The workflows do not require repository secrets, environment secrets, AWS keys or OIDC permissions.

Dependabot proposes weekly Python and GitHub Actions updates. Review and test each proposal through a pull request; do not auto-merge dependency changes.

## 12. Stage 18 scope boundary

Delivered: automated tests, Python compilation, governance audit, Compose/Terraform validation, dependency auditing, weekly scheduled runs, source-only delivery ZIP, embedded build manifest and SHA-256 sidecar.

Not delivered: production AWS deployment, Terraform plan/apply, cloud resource creation, container image build/publish (there is no application Dockerfile yet), formal release management (Stage 20), deployment automation (Stage 21), or the expanded testing strategy (Stage 19).

The platform remains an educational local proof of concept, not a production bank system.

## 13. Rollback

Correct workflow defects through a feature branch and pull request. An administrator may temporarily disable a defective workflow as an emergency measure, but must restore required checks after correction. Reverting the Stage 18 PR removes workflow and artifact code without altering PostgreSQL, Kafka or object-store data.
