# Senior Data Engineer Interview Narrative — Stage 18

I implemented a pull-request quality gate for a local-first banking data platform using GitHub Actions. The pipeline validates the Python 3.14 codebase, runs the Stage 12 data-contract tests and Stage 16 pipeline tests, compiles Python modules, and re-runs the Stage 17 repository governance audit.

I added infrastructure checks against the actual Compose and Terraform directories. Compose configuration is parsed without starting services. Terraform is initialized with no backend and validated against a pinned provider lock file; no cloud resource is created and no AWS credentials are required.

I added dependency vulnerability auditing with pip-audit and weekly Dependabot proposals. The workflow uses read-only `GITHUB_TOKEN` permissions, disables persisted checkout credentials and references third-party actions by immutable commit SHA.

After all validation gates pass on `main`, a delivery job packages the committed repository source, embeds the Git commit and timestamp in a manifest, calculates a SHA-256 checksum and uploads the artifact for a limited retention period. This gives the team a traceable source handoff without confusing artifact creation with production deployment.

I then updated the protected-main ruleset to require the successful CI job contexts. I deliberately left production deployment, Terraform apply, release management and runtime rollout to later stages with separate approvals and controls.

The result is a repeatable quality gate, auditable source artifact and safer promotion path while preserving the local development environment and synthetic-only data policy.
