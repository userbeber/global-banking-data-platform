# 02 — Environment Strategy and Promotion

## Environment model

- **Local:** executable target in this package. Uses Compose + host `.venv`, synthetic data and local credentials.
- **Development:** future isolated cloud account or dedicated shared sandbox. Must be separated from production and cost-controlled.
- **Staging:** future production-like environment using the same immutable artifact intended for production.
- **Production:** future controlled deployment with formal change authorization and operational ownership.

## Promotion gates

Promotion is artifact-based, not branch-copy-based. A candidate moves forward only when the exact commit/artifact digest, component versions, schema/contract compatibility and release manifest are known.

| Gate | Required evidence |
|---|---|
| Source | Protected main, reviewed pull request, full commit SHA |
| Quality | Unit/integration/data-quality/security tests, CI evidence |
| Package | Immutable archive/image digest and component inventory |
| Release | Stage 20 manifest, SemVer, approvals, rollback plan |
| Environment | Configuration review, secret/identity controls, capacity, cost budget |
| Deployment | Change ticket, deployment record, health/smoke results |
| Completion | Operator sign-off, monitoring window, rollback decision |

A successful feature-branch test is not a production release. A merge to `main` is not by itself a deployment authorization.
