# 05 — Decision Rights and Escalation Framework

## 1. Decision principles

- Decisions are made at the lowest competent level with delegated authority.
- Business meaning and business purpose are owned by the relevant business domain.
- Enterprise-wide standards and cross-domain semantics are governed centrally with domain representation.
- Control specialists approve or challenge matters within their formal mandates.
- Technical teams implement approved decisions and preserve evidence; they do not silently redefine business policy.
- Material exceptions are time-bound, risk-assessed, recorded, monitored, and closed or renewed through formal approval.

## 2. Decision-rights matrix

| Decision | Default decision authority | Required input / control gate | Evidence to retain |
|---|---|---|---|
| Enterprise data strategy and funding | Executive Sponsor with executive governance | CDO, CIO, CRO, Finance, business executives | Approved strategy, business case, minutes, funding decision |
| Domain data definition and critical data elements | Relevant Domain Data Owner | Steward, Data Product Owner, source owner, affected consumers | Glossary approval, definition version, CDE rationale |
| Cross-domain canonical definition | Data Governance Council chaired by CDO | Domain owners, enterprise architect, risk/finance as relevant | Decision log, approved standard, dissent and rationale |
| Data product scope and roadmap | Data Product Owner within delegated budget and policy | Users, contributing Data Owners, platform owner | Product charter, backlog, release acceptance |
| Business purpose for new data use | Relevant Data Owner / business authority | Privacy, Legal, Compliance, Risk as applicable | Purpose statement, approval, assessment, use limitation |
| Cross-border data transfer or regional replication | Authorized legal-entity/business authority after required regional control approvals | Regional Privacy Officer, Legal, Compliance, Security | Transfer assessment, legal basis/approval as applicable, data-flow record |
| Technical access implementation | Security/IAM authority and platform custodian | Data Owner's business approval, manager, privacy/control gate as applicable | Access ticket, identity, role, scope, approvals, expiry, logs |
| Security baseline and exception | CISO delegate under security policy | Architecture, system owner, risk owner | Threat/risk assessment, compensating controls, expiry, approval |
| Quality rule and threshold | Domain Data Owner | Steward, product owner, consumers, risk/reporting owners | Rule specification, threshold, test evidence, version |
| Source schema change | Source System Owner | Downstream product owners, engineering, steward, change authority | Change notice, compatibility assessment, test evidence |
| Data contract breaking change | Data Product Owner and relevant Data Owner for semantics | Consumers, platform engineering, architecture review for material change | Contract version, migration plan, consumer acceptance |
| Production release | Platform/service owner under change policy | Engineering tests, security and control sign-offs as required, product acceptance | Pull request, CI results, approval, release record, rollback plan |
| Material model release | Authorized model owner after independent MRM validation | Business owner, data science, compliance/risk as relevant | Model inventory, validation report, approvals, monitoring plan |
| Data incident severity and operational response | Incident Commander under incident policy | Service owner, Data Owner, Security, Privacy, Compliance according to impact | Incident timeline, impact assessment, decisions, communications, actions |
| Retention and deletion schedule | Data Owner / records owner under approved policy | Legal, Privacy, Compliance, Records Management | Schedule, legal hold check, approval, execution evidence |
| Platform capacity and FinOps guardrails | Platform Owner within approved budget | Engineering, Finance, Product Owners | Forecast, cost allocation, threshold, optimization decision |

## 3. Escalation path

### Level 1 — Domain operational resolution

A Data Steward or product operations contact logs the issue, identifies affected data/product, classifies severity, and routes it to the Domain Data Owner, Data Product Owner, source owner, or engineering service owner. Routine definition and quality defects should be resolved at this level where authority exists.

### Level 2 — Cross-domain or material business impact

Escalate to the Data Governance Council or relevant risk/product forum when multiple domains disagree, a critical KPI is affected, a material data product is degraded, a shared definition is disputed, or remediation needs cross-domain prioritization.

### Level 3 — Control, legal, security, or regulatory concern

Immediately involve the responsible Privacy, Legal, Compliance/MLRO, Security, Risk, or MRM function when the issue involves potential unlawful processing, cross-border transfer, suspected data breach, suspicious activity workflow control failure, material model risk, regulatory reporting integrity, or a policy exception.

### Level 4 — Executive decision

Escalate to the Executive Sponsor or designated executive committee when a decision exceeds delegated authority, creates material risk appetite or funding implications, blocks a critical strategic objective, or requires acceptance of residual risk by an authorized executive body.

Internal Audit remains independent and is not the routine escalation owner for operational incidents.

## 4. Proposed response targets

These are portfolio design hypotheses for governance workflow testing, not statutory timelines or regulatory requirements. A real bank must map its incident and legal notification obligations to applicable policy and jurisdiction.

| Priority | Example | Initial acknowledgement target | Owner assignment target | Governance expectation |
|---|---|---:|---:|---|
| P1 Critical | Suspected sensitive-data exposure, material payment/fraud control outage, integrity issue affecting critical reporting | 15 minutes | 30 minutes | Immediate incident bridge; notify relevant control functions without delay |
| P2 High | Critical product unavailable or materially incorrect; key reconciliation failure | 30 minutes | 1 hour | Same-day remediation plan and business-impact update |
| P3 Medium | Degraded non-critical data product; quality breach with bounded impact | 1 business day | 2 business days | Domain backlog and weekly review |
| P4 Low | Metadata improvement or low-impact defect | 3 business days | 5 business days | Prioritized through normal product backlog |

Targets above describe acknowledgement and ownership, not guaranteed resolution or legal notification deadlines.

## 5. Required escalation record

Each escalated issue must record: unique issue/incident ID; detection time and time zone; affected legal entities, regions, domains, products, consumers, and data classes; severity and impact rationale; accountable incident/decision owner; consulted control functions; containment; customer/business/regulatory impact assessment; decisions and approvers; evidence links; remediation; target date; residual risk; communications; closure approval; and lessons learned.

## 6. Decision log standard

For each material decision capture: ID; date; decision owner; decision statement; context; options considered; rationale; affected goals/KPIs/data products; risk and privacy implications; consulted roles; approval evidence; effective date; review date; and conditions/expiry. Link technical architecture decisions to ADRs and business policy decisions to the governance register.
