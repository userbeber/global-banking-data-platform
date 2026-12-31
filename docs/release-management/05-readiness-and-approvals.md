# 05 — Release readiness and approval gates

A successful unit-test run alone is not release approval. The Release Manager assembles evidence; accountable owners review the evidence and decide.

## Mandatory readiness checklist

| Gate | Evidence required | Accountable review |
|---|---|---|
| Source identity | Merged PR, exact main commit, clean tree, unique version | Release Manager |
| Build and tests | Required CI checks, unit/integration/regression tests | Platform Engineering |
| Data contract/schema | Compatibility report, consumer inventory, migration status | Data Contract Owner |
| Data quality | DQ regressions, expected totals/counts, reconciliation evidence | Data Product Owner |
| Security | Dependency/security results, secret scan, SBOM/provenance when configured | Security Owner |
| Infrastructure | Terraform plan review, impact/dependencies and recovery implications when changed | Platform/Cloud Owner |
| Performance | Benchmark or load-test evidence when change can affect capacity/SLOs | Engineering Owner |
| UAT | Business acceptance against defined use cases where user-facing behavior changes | Business Owner |
| Defects | Blocking defects closed or formal risk exception recorded | Release Manager + owner |
| Operations | Monitoring, alerts, support contacts, runbook and recovery steps | Operations Owner |
| Migration | Ordered migration/backfill/replay plan with validation | Data/Platform Owner |
| Rollback/recovery | Previous artifact identified; data recovery plan tested or explicitly qualified | Operations + Data Owner |
| Approvals | Named approval records with UTC timestamps | Required approvers |

## Approval statuses

The automated release validator accepts only `approved` for each required approver. `pending`, `rejected`, and `waived` statuses block automated release readiness. A risk exception must be separately documented with its risk owner, compensating controls, expiry and approving authority; it does not silently bypass the automated gate. An approval record is not a checkbox filled by the author.

## Risk-based approval

The required approvers depend on the affected components:

- contract/schema change: Data Contract Owner and affected consumer owner;
- payment amounts, balances, settlement or reconciliation: Finance/Data Product Owner;
- IAM, encryption, secrets or network policy: Security Owner;
- Terraform or cloud resource change: Platform/Cloud Owner;
- data retention, privacy or access-control change: Data Governance/Privacy/Security as required;
- model change: Model Risk/Business Owner where applicable.

## Defect exceptions

A waiver must include defect ID, severity, business/data impact, compensating controls, named risk owner, expiry date and approving authority. Critical data-integrity or security risks should not be waived through an informal release note.

## Current project state

Stage 19 passed 57 local tests and the local CI script at the time of the Stage 20 handoff. That is useful engineering evidence, but it does not automatically satisfy future release-specific UAT, business signoff, security approval, production infrastructure plan review or migration/rollback signoff. Record only current evidence and rerun it for the exact release commit.
