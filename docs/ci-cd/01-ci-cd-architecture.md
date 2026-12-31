# Stage 18 — CI/CD Architecture

## Goal

Use consistent quality gates for every PR into `main` and every update to `main`. A successful main-branch run also creates a source bundle with revision metadata and a checksum.

## Pipeline stages

| Stage | Trigger | Validation or action | Outcome |
|---|---|---|---|
| Python tests | PR, push main, manual, weekly | Install pinned requirements; run unit tests; compile Python; governance audit; whitespace check | `CI / Python tests` |
| Infrastructure validation | PR, push main, manual, weekly | Compose config; Terraform fmt; init without backend; validate | `CI / Infrastructure validation` |
| Dependency audit | PR, push main, manual, weekly | `pip-audit` against `requirements-stage-16.txt` | `CI / Dependency audit` |
| Delivery artifact | Successful push to main only | Check tracked-file safety; git archive; manifest; SHA-256 | Uploaded Actions artifact |

## Trigger design

- `pull_request` targeting `main`: validate before merge.
- `push` to `main`: validate the merged commit.
- `workflow_dispatch`: maintainer-initiated rerun.
- Weekly schedule: detect changes in dependency advisories without a code push.

## Execution model

The three CI jobs run independently on GitHub-hosted Ubuntu runners. The delivery job depends on all three and runs only on a push to `main`. A failed or cancelled quality gate prevents artifact delivery.

The CI workflow uses immutable action commit SHAs and read-only `contents` permissions. No cloud credentials are injected.

## Scope boundary

The workflow validates repository source and produces a source artifact. It does not provision or deploy runtime infrastructure, start Redpanda or SeaweedFS, or access PostgreSQL data.
