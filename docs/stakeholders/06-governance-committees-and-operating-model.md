# 06 — Governance Committees and Operating Model

## 1. Governance forum design

The bank should use a small number of decision-making forums with explicit charters. Meetings are not a substitute for delegated authority or documented approvals. Cadences below are proposed operating assumptions for the portfolio and should be adjusted to business criticality and regional requirements.

## 2. Forums

| Forum | Chair | Core membership | Proposed cadence | Purpose and decision rights | Outputs |
|---|---|---|---|---|---|
| Executive Data & Transformation Steering Committee | Executive Sponsor | CDO, CIO, CRO, Finance, Compliance, business executives, regional representatives | Monthly; quarterly value deep dive | Strategy, investment, material scope changes, strategic risk escalation, benefits realization | Decisions, funding, priority changes, executive actions |
| Enterprise Data Governance Council | CDO | Domain Data Owners, Data Product Owners, Data Architecture, Privacy, Security, Risk, Compliance, regional delegates | Monthly | Enterprise policies, glossary standards, CDE framework, cross-domain disputes, ownership gaps, quality trends | Approved standards, decision log, escalations, policy actions |
| Domain Data Working Groups | Domain Data Owner | Data Stewards, source owners, product owners, engineers, key consumers | Biweekly; weekly during onboarding/change | Domain semantics, source quality, data contracts, quality incidents, domain backlog | Domain definitions, rule changes, remediation plans, change proposals |
| Data Architecture Review Board | Enterprise/Data Architect | Platform owner, domain architects, engineering, security, privacy, operations | Biweekly or per material design | Architecture patterns, non-functional design, integration, technology exceptions, cross-region architecture | Architecture decisions, approved patterns, conditions and exceptions |
| Financial Crime Data & Model Forum | MLRO / Financial Crime executive | Fraud operations, AML, Risk, Data Owners, Data Science, MRM, Privacy, Security | Monthly; operational metrics more frequently | Alert/case data, label quality, model monitoring, control coverage, typology feedback | Use-case approval, issue actions, model/data control escalations |
| Model Risk Committee | MRM governance chair | Independent validators, model owners, Risk, Compliance, business sponsors | Per model gate and periodic portfolio review | Model classification, validation outcomes, limitations, conditions, monitoring and retirement | Model approval conditions, findings, inventory decisions |
| Security, Privacy & Data Access Review | CISO / delegated control chair, with regional privacy representation | Security, Privacy, Legal, Compliance, Data Owners, platform and application owners | Monthly; urgent reviews as required | High-risk access, new processing purposes, transfer/retention questions, exceptions, security architecture | Approved/rejected decisions, conditions, control actions |
| Data Product Review | Data Product Owner | Users, contributing Data Owners, platform operations, engineering, stewards | Monthly; sprint/product cadence as needed | Adoption, product SLOs, quality, backlog, usability, release readiness | Product roadmap, acceptance, customer feedback, defect priorities |
| Incident and Problem Review | Service owner / Incident Manager | Engineering, operations, Security, affected domain owners, relevant control functions | During incident; post-incident review after material events | Incident command, containment, restoration, root cause, corrective actions | Incident record, postmortem, control improvements |

## 3. Committee charter minimum fields

Every forum must have: purpose; scope; chair; members and alternates; quorum; decision rights; matters reserved to other authorities; required pre-read; meeting cadence; minute owner; decision and action log; escalation route; conflict-of-interest approach; and annual charter review.

Quorum must include the accountable domain or control roles for the decision under consideration. A meeting cannot waive mandatory privacy, legal, security, compliance, or model-risk approvals simply because a forum has quorum.

## 4. Governance operating cycle

1. **Propose:** domain or platform team raises a policy, definition, access, quality, architecture, or product decision.
2. **Classify:** determine affected domains, data classification, regions/legal entities, criticality, consumers, and decision authority.
3. **Prepare:** steward/product owner prepares impact analysis, options, lineage, risk, cost, and proposed decision.
4. **Consult:** obtain domain, engineering, architecture, and relevant control input; consult affected regions.
5. **Decide:** authorized owner or committee records approve/reject/conditional decision and any expiry.
6. **Implement:** assigned team makes the controlled change, tests it, updates contracts/catalog/lineage/runbooks, and communicates it.
7. **Verify:** owner checks the outcome and required evidence; unresolved conditions remain open.
8. **Review:** periodically assess effectiveness, adoption, exception age, quality, access, and benefit realization.

## 5. Standing governance metrics

- Percentage of critical data elements with an assigned, active Data Owner and Steward.
- Percentage of production data products with accountable business and technical owners.
- Percentage of critical data products with approved contracts, classification, lineage, and quality rules.
- Number and age of unresolved cross-domain definition disputes.
- Number of overdue access recertifications and policy exceptions.
- Data quality incident count, impact, recurrence, and time to remediation.
- Percentage of model/data product releases with required approvals and evidence.
- Product adoption and consumer satisfaction, interpreted with context rather than as vanity metrics.

## 6. Regional representation

Each region should nominate delegates for relevant forums. Regional delegates identify legal-entity, regulatory, language, operating-calendar, and data-localization impacts. Global decisions must document regional assessment and any approved local variation. A local variation requires an owner, rationale, scope, compensating controls where appropriate, and review date.
