# 10 — Requirements change control

## 1. Purpose

Requirements change as business priorities, source systems, threats, jurisdictions and data products evolve. Change control ensures a new requirement or alteration does not silently break consumers, weaken controls or invalidate business-value assumptions.

## 2. Change request minimum fields

- Change ID and requester.
- Requirement ID(s) affected or proposed new ID.
- Reason and business outcome.
- Priority and urgency.
- Business owner and accountable approver.
- Affected goals, KPIs, use cases, stakeholders and data products.
- Schema/API/event compatibility impact.
- Security, privacy, legal and jurisdiction impact.
- Operational, capacity, reliability and recovery impact.
- Cost/TCO and benefit impact.
- Verification, migration and rollback approach.
- Target release and implementation owner.

## 3. Impact analysis checklist

1. Which business goal or control is served?
2. Which product consumers and downstream datasets are affected?
3. Does the change alter grain, keys, semantics, schema, classification or retention?
4. Is the change backward-compatible? If not, what is the versioning and migration plan?
5. Are data contracts, lineage, quality rules and reconciliation changed?
6. Are access policies, privacy purpose, regional transfer or retention changed?
7. Are SLIs/SLOs, capacity, cost, RTO or RPO affected?
8. Which tests and evidence must change?
9. Does the change alter claimed business value, baseline or KPI definition?
10. What is the rollback or consumer transition plan?

## 4. Approval model

| Change type | Required approval |
|---|---|
| Business meaning, KPI or product scope | Relevant Business/Data Owner and Product Owner |
| Cross-domain definition or shared contract | Data Governance Council / designated data architecture authority |
| Security, privacy or access policy | CISO delegate and Privacy/Compliance owner as applicable |
| Regulatory interpretation or reporting rule | Authorized Compliance/Regulatory Reporting owner and Legal as required |
| Platform architecture / infrastructure | Platform Architect and Operations/Security reviewers |
| Service objective, RTO or RPO | Product Owner, Operations and relevant Risk owner |

A developer may propose a change but cannot approve business meaning, access policy or regulatory interpretation outside their delegated authority.

## 5. Versioning and deprecation

Use semantic versioning where appropriate for APIs and published contracts: major for incompatible changes, minor for backward-compatible additions, patch for compatible corrections that do not change meaning. Schema-specific compatibility rules must be stated for each format/registry. Consumers receive notice, migration window and support route before breaking changes. Deprecation includes telemetry on remaining consumers and a retirement decision.

## 6. Baseline management

A baseline is an approved, versioned snapshot of requirements and acceptance criteria for a release. A change after baseline requires a change record, impact analysis and approval. The repository's Git commit identifies the exact documentation state; the release manifest links code, schema, infrastructure and test artifacts to that state.

## 7. Emergency change

Emergency changes are limited to contain an active incident or material risk. They still require an identified incident/change owner, minimum security review, traceable commit, post-implementation validation and retrospective approval within the bank's policy-defined period. Emergency status does not remove auditability.

## 8. Retire or defer

A deferred requirement retains its ID, rationale, owner, dependency and review date. A retired requirement records reason, replacement (if any), affected consumers and data retention/disposition consequences. Never silently delete a requirement that has been used in an approved release.
