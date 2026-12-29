# 12 — Environment and Deployment Topology

## 1. Environments

| Environment | Purpose | Data policy | Deployment gate |
|---|---|---|---|
| Dev | Feature development and experimentation | Synthetic only | Developer checks and pull request. |
| Test | Automated unit/integration/E2E tests | Synthetic fixtures | CI quality and security checks. |
| QA | Functional, data quality and performance qualification | Synthetic or formally masked | QA sign-off and evidence. |
| Staging | Production-like release rehearsal | Synthetic/masked, production-like schema | Release approval and rollback rehearsal. |
| Production | Approved business workloads | Governed real data under controls | Change approval, monitoring and support coverage. |

No real production dataset is required for this portfolio. Local work runs as a Dev/Test profile. QA and Staging are logical deployment stages; they need not all run simultaneously on the laptop.

## 2. Local workstation profile

The diagnostic session showed Ubuntu seeing approximately 7.8 GiB of memory. Therefore:

- Start with a minimal profile: object storage, PostgreSQL source, Python ingestion job and SQL query engine.
- Add Kafka only when testing the streaming path.
- Add Spark local mode for bounded transformation tests.
- Add Airflow only for orchestration exercises; it is memory-intensive.
- Run one heavy profile at a time; set container memory/CPU limits.
- Keep Kubernetes optional and do not install/run a cluster for the baseline.
- Do not start Kafka, Spark, Airflow, BI, ML and multiple databases simultaneously by default.

## 3. AWS environment topology

Separate accounts or strongly isolated environments for non-production and production. Use infrastructure modules with environment-specific variables, remote state protections, explicit approval for production changes and no shared mutable resources across environments.

## 4. CI/CD flow

```mermaid
flowchart LR
  BR[Feature branch] --> PR[Pull request]
  PR --> LINT[Lint, unit, schema and security checks]
  LINT --> BUILD[Build immutable artifacts]
  BUILD --> TEST[Deploy to test and integration tests]
  TEST --> QA[QA / performance / DQ gates]
  QA --> STAGE[Staging rehearsal]
  STAGE --> APPROVE[Protected approval]
  APPROVE --> PROD[Production deployment]
  PROD --> VERIFY[Smoke tests and monitoring]
  VERIFY --> ROLLBACK[Rollback if release health fails]
```

## 5. Release rules

Use immutable, versioned artifacts; pin dependencies and container image digests for controlled environments; apply database/schema migrations with compatibility plans; deploy backward-compatible producer/consumer changes; use feature flags or canary/blue-green strategies where supported; keep rollback and data correction plans separate.

## 6. Kubernetes position

Kubernetes/EKS is optional. The reference architecture may include EKS for an organization with a mature platform engineering function and demonstrated portability/operational need. The default target should prefer managed services or ECS/Fargate where they meet requirements with lower operational burden. Kubernetes should not be added solely to make a portfolio appear complex.
