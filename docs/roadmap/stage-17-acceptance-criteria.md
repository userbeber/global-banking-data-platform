# Stage 17 — Acceptance Criteria

1. Establish short-lived feature-branch workflow with `main` as protected integration branch.
2. Apply branch naming and Conventional Commit policies.
3. Add PR template, CODEOWNERS, and structured issue templates.
4. Apply `.gitattributes` and commit message template.
5. Add reviewed, opt-in local Git hooks and installation / removal scripts.
6. Add repository audit, work-branch, policy-validation, and annotated release-tag helpers.
7. Define GitHub branch rules; activate protection on `main` manually.
8. Keep secrets, real banking data, local environments, Terraform state, and generated outputs outside Git.
9. Validate policy tests and all existing project tests.
10. Merge Stage 17 through a pull request and verify remote synchronization.
11. Defer CI status checks and delivery automation to Stage 18.
