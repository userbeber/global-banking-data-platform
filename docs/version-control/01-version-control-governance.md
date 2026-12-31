# 01 — Version-Control Governance

## Objective

Make every change to platform source, contracts, infrastructure, and operational documentation attributable, reviewable, testable, and reversible.

## Governance principles

1. **Traceability:** every meaningful change has a commit and PR record.
2. **Least privilege:** only authorized maintainers can change protected repository settings or merge into `main`.
3. **Review before integration:** new work is proposed on a short-lived branch.
4. **Reproducibility:** commit source, lock files, migrations, schemas, and tests needed to recreate behavior.
5. **Separation of duties:** code changes and production data operations are separate approvals and audit events.
6. **Data minimization:** Git must not contain real customer or banking data.
7. **Recoverability:** prefer revert commits over rewriting shared history.

## Roles

| Role | Responsibility |
|---|---|
| Repository administrator | Repository settings, rulesets, access, security configuration |
| Platform maintainer | Branch creation, source changes, tests, PR preparation |
| Reviewer / domain owner | Correctness, contracts, quality, security, operational impact |
| Release owner | Release readiness, version tag, change communication |

For the current single-maintainer learning repository, one person may perform multiple roles. The PR and audit trail should still be retained. In a real bank, separate privileged duties and approvals according to internal policy.

## Policy hierarchy

GitHub branch rules and access controls are authoritative for remote changes. Local scripts and hooks are developer safeguards. Documentation explains the process but does not replace enforcement.
