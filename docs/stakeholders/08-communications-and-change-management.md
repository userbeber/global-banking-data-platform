# 08 — Stakeholder Communications and Change Management

## 1. Objectives

Communication and change management ensure that stakeholders understand the platform's purpose, know what is changing, can perform their responsibilities, and adopt trusted data products. Communications must distinguish approved facts from target-state proposals and must not overstate production readiness or regulatory compliance.

## 2. Stakeholder communication plan

| Audience | Information needed | Channel / artifact | Proposed cadence | Owner |
|---|---|---|---|---|
| Executive Steering Committee | Outcomes, cost, risk, milestone status, decisions, benefit realization | Executive dashboard and decision paper | Monthly; quarterly value review | Program Director / CDO |
| Domain Data Owners | Quality, definitions, ownership gaps, access and policy decisions, incidents | Domain scorecard and decision log | Monthly; urgent escalation as needed | Data Governance Office |
| Data Stewards | Definitions, quality exceptions, lineage, metadata tasks, remediation | Steward forum and workflow queue | Weekly or biweekly | Domain Steward Lead |
| Data Product Consumers | Product purpose, availability, schema changes, known limitations, support | Catalog page, release notes, consumer forum | Per release; monthly product review | Data Product Owner |
| Engineering and Operations | Technical changes, service health, deployment, incidents, capacity | Pull requests, runbooks, change records, operations review | Each change; weekly service review | Engineering / Platform Owner |
| Risk, Compliance, Privacy, Legal, Security | New processing, controls, incidents, exceptions, evidence | Formal assessments and controlled decision records | At design/change gates and as required | Relevant control owner |
| Regional business and control delegates | Local scope, residency, reporting, operational impacts | Regional working group and localized impact assessment | Monthly and for material changes | Regional Domain Delegate |
| Internal Audit | Evidence availability, audit scope, remediation status | Approved evidence repository and audit responses | According to audit plan | Control owners; Audit maintains independence |

## 3. Change classification

| Change class | Examples | Minimum controls |
|---|---|---|
| Standard / low risk | Documentation correction, backward-compatible metadata addition | Peer review, automated checks, record change, notify impacted consumers as relevant |
| Normal / planned | New source, new KPI, transformation logic change, compatible contract evolution | Impact assessment, owner consultation, tests, change approval, release notes, rollback or recovery plan |
| High risk / material | Breaking schema change, new sensitive-data purpose, cross-region replication, model logic change, critical control change | Formal Data Owner and control reviews, regional/legal assessment where required, architecture/model/security gates, consumer migration plan, controlled deployment |
| Emergency | Containment or restoration to address active incident | Incident Commander authority, documented rationale, minimum safe change, post-implementation review and retrospective approvals where policy permits |

## 4. Change adoption lifecycle

1. Identify affected stakeholder groups and impacted roles.
2. Explain the business reason, expected behavior change, scope, and what is not changing.
3. Assess impacts on processes, data definitions, access, reports, controls, training, and regional operations.
4. Engage representatives early; capture concerns and decisions.
5. Prepare role-specific training, examples, user guides, and support arrangements.
6. Pilot with a controlled user group when risk and scope permit.
7. Release with clear version, effective date, support channel, known limitations, and migration steps.
8. Measure adoption, errors, support demand, user feedback, and realized value.
9. Address resistance or unintended consequences and update the change record.

## 5. Training requirements

- Data Owners: accountability, CDEs, quality decisions, permitted use, and escalation.
- Data Stewards: glossary, metadata, lineage, quality issue lifecycle, evidence, and stewardship tools.
- Product Owners: product lifecycle, contracts, consumer communication, SLOs, and acceptance.
- Engineers and Custodians: secure coding, IAM, data classification, lineage, testing, incident handling, and change policy.
- Business Consumers: approved use, interpretation, limitations, access rules, and reporting definitions.
- Control functions: platform architecture, data flows, control evidence, and role-specific review procedures.

## 6. Adoption and effectiveness measures

Measure more than attendance. Example indicators include percentage of assigned owners completing role training; owner and steward coverage; product consumer activation; repeated use by approved personas; contract and glossary comprehension; reduction in recurring data-quality defects; consumer satisfaction; time to resolve ownership disputes; and percentage of releases with timely consumer notification.

Targets must be baselined and approved. High adoption is not automatically good if access is inappropriate or consumers use data outside its permitted purpose.
