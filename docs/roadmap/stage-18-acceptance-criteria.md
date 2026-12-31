# Stage 18 — Acceptance Criteria

1. Add GitHub Actions CI for PRs targeting `main`, pushes to `main`, manual runs and weekly scheduled validation.
2. Run the complete Python unit test suite using Python 3.14 and `requirements-stage-16.txt`.
3. Compile Python source, scripts and tests; run the Stage 17 governance audit and whitespace checks.
4. Validate `infra/local/compose.yaml` without starting local containers.
5. Validate `infra/terraform/aws-reference` formatting and HCL/provider schema with `terraform init -backend=false` and `terraform validate`.
6. Audit pinned Python dependencies with `pip-audit`; fail on known vulnerabilities and require human-reviewed remediation.
7. Use read-only GitHub token permissions, no cloud credentials and immutable action commit references.
8. Create a source-only ZIP on successful pushes to `main`, embed a build manifest and publish a SHA-256 sidecar.
9. Reject tracked credentials, Terraform state/plans, generated data, local databases and artifact/log directories from source delivery bundles.
10. Configure Dependabot for weekly Python and GitHub Actions update PRs.
11. Add the three CI job contexts as required checks in the existing `main` ruleset after they have run successfully.
12. Verify CI and artifact delivery without changing PostgreSQL data, local data volumes or AWS resources.
13. Keep formal release management (Stage 20) and deployment automation (Stage 21) outside this stage.
