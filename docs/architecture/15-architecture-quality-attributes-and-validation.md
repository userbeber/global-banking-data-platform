# 15 — Architecture Quality Attributes and Validation

## 1. Quality attribute scenarios

| Attribute | Scenario | Verification evidence |
|---|---|---|
| Security | An analyst attempts to read a restricted AML case field | Access denied, audit event emitted, no sensitive value in logs. |
| Privacy | A regional customer identifier is exported to an unauthorized region | Policy/test blocks transfer and records the decision. |
| Reliability | A consumer restarts after processing some events | Replay is idempotent; no unexplained duplicates or missing control totals. |
| Performance | Synthetic payment stream is processed under a documented load profile | Throughput/latency histogram, CPU/memory and backlog metrics. |
| Scalability | Input volume increases by defined factor | Bottleneck and scaling behavior documented; no linear scaling claim without measurement. |
| Interoperability | Producer publishes a backward-compatible schema version | Compatibility test and consumer regression evidence. |
| Maintainability | A transformation change is reviewed and released | Tests, lineage diff, ADR/change record and rollback path. |
| Recoverability | Curated output is lost and rebuilt from retained input | Restore/replay log, checksum/control-total comparison and measured recovery time. |
| Cost transparency | A workload runs in an environment | Owner/environment tags and workload cost attribution method exist. |

## 2. Required architecture reviews

- Requirements traceability review.
- Data-flow and trust-boundary review.
- Threat modeling and privacy review.
- Source-system impact review.
- Data contract/schema compatibility review.
- Capacity and workload review.
- Recovery and dependency review.
- Cost and operational readiness review.

## 3. Architecture validation checklist

- All seven data products have producer, consumer, owner and interface.
- Each source has an approved ingestion pattern and source impact limits.
- Raw-to-curated lineage can be reconstructed.
- Critical data quality and financial reconciliations are executable.
- Sensitive data is classified and access-controlled.
- Region and legal-entity boundaries are represented.
- Service SLO, RTO and RPO map to deployable dependencies.
- CI/CD blocks known critical defects.
- A local deployment profile fits the actual workstation resource budget.
- AWS reference architecture has a cost estimate and teardown plan before provisioning.

## 4. Evidence status

Use an evidence table with status values: Not started, Designed, Implemented locally, Tested locally, AWS reference only, Deployed in AWS, Verified in AWS. Each status needs evidence link, date, version, tester and limitation. Never mark AWS deployed/verified based only on a local test or Terraform plan.

## 5. Stage 9 exit criteria

Stage 9 is complete when all architecture views, major interfaces, trust boundaries, technology decisions, environment topology, quality scenarios, ADR and requirement traceability are reviewed and version-controlled. It does not mean every architecture component has been implemented.
