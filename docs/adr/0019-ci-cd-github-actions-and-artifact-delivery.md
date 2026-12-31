# ADR-0019 — GitHub Actions CI/CD and Source Artifact Delivery

- **Status:** Proposed for Stage 18 implementation
- **Date:** 2026-12-31
- **Decision owners:** Platform engineering owner; repository maintainer

## Context

Stage 17 established protected `main`, Conventional Commits, pull-request governance and local Git hooks. The repository now needs repeatable remote validation so a pull request cannot be accepted solely on local test output.

The project is local-first and runs on Windows 11 / Ubuntu WSL2. It has a Python 3.14 test suite, pinned Stage 16 dependencies, Docker Compose configuration and an AWS Terraform reference. AWS resources are disabled by default. There is no application Dockerfile or production runtime deployment target.

## Decision

Use GitHub Actions for pull-request and main-branch CI. Run Python tests, Python compilation, Stage 17 governance audit, Compose configuration validation, Terraform formatting/initialization/validation and a Python dependency audit.

After all quality gates pass on a push to `main`, create a source-only Git archive, embed a build manifest, calculate a SHA-256 sidecar and upload the artifact to GitHub Actions for 14 days.

Actions are pinned by immutable commit SHA. Workflow token permissions are read-only. Dependabot proposes weekly Python and GitHub Actions updates. The `main` ruleset will require the three successful CI job contexts after they have appeared in GitHub.

## Safety boundaries

- No AWS credentials, GitHub write tokens, cloud OIDC role or environment secrets are required.
- Terraform is initialized with `-backend=false`; no plan or apply runs in CI.
- Compose configuration is parsed only; no local service is started.
- The delivery script requires clean `main`, checks tracked paths for secrets/state/generated files and archives only committed files.
- Delivery is a source artifact, not a deployable container image or production release.
- PostgreSQL data and local named volumes are outside this workflow.

## Consequences

Benefits: consistent PR checks, traceable source handoff, dependency alerting, low-cost hosted runner use and clearer promotion controls.

Trade-offs: workflow maintenance and provider downloads add CI time; the first Terraform initialization needs network access; dependency advisories may block PRs and require explicit remediation.

## Follow-on stages

- Stage 19 expands integration, end-to-end, performance, regression and UAT testing.
- Stage 20 defines formal versioned releases and release notes.
- Stage 21 introduces reviewed deployment automation and environment approvals where appropriate.
