# 07 — Operational and recovery requirements

## 1. Operating model

Every production-intended component must have an owner, service description, dependency map, health check, alert route, runbook, deployment procedure, backup/recovery approach and support tier. Local demonstrations mirror this discipline in a smaller profile.

## 2. Operations requirements

| ID | Priority | Requirement | Verification |
|---|---|---|---|
| OPS-001 | Must | Each pipeline and service shall expose health/status and its latest successful processing time. | Health endpoint and metadata test. |
| OPS-002 | Must | Logs shall include timestamp, service, environment, severity, run/correlation ID and structured error code without leaking secrets or restricted payloads. | Log schema and sensitive-data scan. |
| OPS-003 | Must | Metrics shall include throughput, latency, error count/rate, backlog/lag, resource use and data freshness for relevant components. | Metrics endpoint/dashboard check. |
| OPS-004 | Must | Alerts shall have severity, owner, trigger, runbook and escalation route. | Alert rule review and simulated alert. |
| OPS-005 | Must | Deployment shall be repeatable and versioned, with configuration separated by environment. | Rebuild and deployment rehearsal. |
| OPS-006 | Must | Changes to schemas, infrastructure, pipeline logic and access policy shall be peer-reviewed and traceable to a requirement or approved change. | Pull request audit. |
| OPS-007 | Must | Backup scope, frequency, encryption, retention, restore procedure and owner shall be documented for stateful components. | Backup configuration review. |
| OPS-008 | Must | Restore tests shall verify both data integrity and application usability; a successful backup job alone is insufficient evidence. | Restore exercise. |
| OPS-009 | Must | Each critical product shall have approved Recovery Time Objective (RTO) and Recovery Point Objective (RPO) before production release. | Product owner and risk approval. |
| OPS-010 | Should | The platform shall support deployment rollback or forward-fix procedures for application, schema and infrastructure releases. | Failed-release rehearsal. |
| OPS-011 | Must | Capacity and cost metrics shall be collected for local workloads and future cloud estimates. | Benchmark/cost report. |
| OPS-012 | Must | A service retirement shall include consumer notification, data retention/deletion review, dependency removal and access revocation. | Retirement checklist test. |

## 3. Proposed service tiers

| Tier | Examples | Proposed service objective | Recovery objective |
|---|---|---|---|
| Tier 1 — Critical | Payment event ingestion, fraud feature path, core risk/reporting data | Proposed 99.9% monthly availability; product-specific freshness targets | RTO/RPO must be set by business impact analysis; no assumed universal value. |
| Tier 2 — Important | Customer 360, credit risk, AML case analytics | Proposed 99.5% monthly availability | Owner-approved RTO/RPO after impact analysis. |
| Tier 3 — Standard | Historical analytics, development catalog, noncritical reports | Best-effort or approved lower objective | Recover from reproducible source/configuration and defined backup policy. |

These tiers are a starting proposal. Product owners, operations, security and risk must approve final objectives. Availability excludes must be clearly defined in a service agreement and should not be used to hide recurring failure.

## 4. RTO and RPO definitions

- **RTO:** maximum targeted time to restore the service after a disruption.
- **RPO:** maximum targeted data loss measured as time between the last recoverable point and the disruption.

RTO/RPO must be set from business impact and data criticality, not chosen because a tool has a convenient default. Recovery tests record actual elapsed time, recovered watermark, lost/replayed events and reconciliation results.

## 5. Local recovery demonstration

The local profile must demonstrate: backup of a stateful synthetic dataset; backup manifest and checksum; deliberate removal or corruption of a disposable test copy; restore into an isolated target; record-count and checksum/reconciliation checks; pipeline restart and product query; measured restore duration and recovered data watermark. The test must never destroy the only copy of project documentation or user files.

## 6. Operational readiness gate

A service is not operationally ready until ownership, dashboard/metrics, alerts, runbooks, secret handling, backup/restore evidence, capacity assumptions, deployment rollback and escalation paths are reviewed. Exceptions must have approver, scope, compensating control and expiry.
