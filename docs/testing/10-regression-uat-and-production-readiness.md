# 10 — Regression, UAT and Production Readiness

## Regression

The golden currency-summary test is a regression guard: a code change that changes the expected per-currency counts or exact minor-unit totals fails. Existing tests from contracts, pipeline transformations, version-control governance and artifact-safety remain in the full test discovery run.

Every material defect should result in a test that reproduces the defect before its fix. Keep that test after the fix so the issue cannot silently return.

## UAT

The `uat-test-cases.csv` file is a starter template for payment operations, fraud/AML, finance and platform stakeholders. It defines expected business outcomes and evidence fields. No approval is inferred from an automated test. The relevant business owner must record their own decision, date, evidence and exceptions.

## Local release-readiness gate

At minimum, confirm:

- Unit, contract, data-quality, reconciliation, regression and security tests pass.
- Critical financial invariants are tested with golden expectations.
- Optional integration and benchmark results are labeled with their actual environment, if run.
- UAT is approved by the accountable business owner before claiming business acceptance.
- Security, monitoring, backup/restore, access control and operational readiness have appropriate evidence before any production release.

Stage 19 produces testing evidence. It does not itself release or deploy the platform; those belong to later lifecycle stages.
