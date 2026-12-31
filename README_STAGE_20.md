# STEP 20 — RELEASE MANAGEMENT

## Purpose

Stage 20 turns tested changes into a formally identified, evidence-backed, approved release. It does **not** deploy the release. Deployment is Stage 21.

The release identity is an exact Git commit + Semantic Version + release manifest + immutable artifact digest + review/approval evidence. Never release a moving reference such as `latest` or a branch name alone.

## Scope implemented by this package

- Release policy, lifecycle, approval gates, hotfix and rollback procedures.
- Semantic Versioning (SemVer 2.0.0) rules for application/API versions.
- Release manifest template for application, pipelines, contracts, schemas, infrastructure, DQ rules, models, artifact digests, validation evidence, approvals and operational plans.
- A dependency-free Python release-control tool for SemVer validation, manifest readiness validation, and a read-only release dry run.
- Unit tests for the release-control tool.
- Package-index updater that appends a Stage 20 entry without replacing the existing index.

## Safety boundaries

1. Do not create or push a Git tag during Stage 20 implementation.
2. Do not publish a GitHub Release during Stage 20 implementation.
3. Do not deploy infrastructure or applications. That belongs to Stage 21.
4. Do not include `infra/local/.env`, credentials, private keys, Terraform state, local databases, Docker volumes, generated raw data, or local object-store content in a release archive.
5. Use synthetic data only in this educational project.
6. A previous release is never overwritten or retagged. Correct it with a new version.
7. Approval identities and evidence must be real. Do not fill them with invented names or `PASS` values.

## Repository integration

Copy the contents of this ZIP into the repository root. The archive contains only Stage 20 paths. Review `git status` before continuing.

Activate the existing virtual environment and run:

```bash
# Navigate to the project repository.
cd ~/projects/global-banking-data-platform

# Activate the existing Python environment.
source .venv/bin/activate

# Run the Stage 20 release-management tests.
python -m unittest tests.test_stage20_release_management -v

# Run every project test, including Stage 20.
python -m unittest discover -s tests -v

# Check a valid SemVer example. This does not create a tag.
python scripts/release/manage-release.py check-version 0.1.0-rc.1

# Run the read-only release dry-run after this feature is merged to main.
python scripts/release/manage-release.py plan --version 0.1.0-rc.1

# Update the package index idempotently.
bash scripts/release/update-package-index.sh

# Review the full patch and whitespace.
git status --short
git diff --check
git diff -- PACKAGE_INDEX.md
```

The dry run requires a clean local `main`, `origin/main` fetched and synchronized, and an unused version tag. It performs read-only Git commands only. It does not write a manifest, create a tag, publish a release, or deploy anything.

## Implementation lifecycle

1. Apply package to a feature branch created using the repository's Stage 17 helper.
2. Review every new file and inspect the package index change.
3. Run focused tests, all tests, and the existing Stage 18 local CI script.
4. Push the feature branch and create a PR. Do not commit directly to `main`.
5. Wait for the existing required checks and review approval; squash-merge according to repository policy.
6. Synchronize local `main` and rerun validation.
7. Only after a separate release decision, populate a real manifest, gather evidence and approvals, execute the documented release process, and publish a GitHub Release.
8. Stage 21 will deploy that exact release identity.

## Release policy highlights

- Stable releases are cut from a reviewed, tested commit reachable from protected `main`.
- Use annotated tags; signed tags are recommended where release signing keys are provisioned.
- A release version is unique and immutable.
- A release candidate uses a SemVer pre-release suffix such as `0.1.0-rc.1`.
- A release manifest records independent component versions; do not assume the application version also versions every data contract, schema, model or Terraform module.
- A release is blocked when a mandatory validation gate, approval, migration plan, rollback/recovery plan, or operational runbook is missing.
- A successful software rollback does not automatically reverse data mutations. Data recovery and replay must be planned separately.

See `docs/release-management/` for the complete operating model.
