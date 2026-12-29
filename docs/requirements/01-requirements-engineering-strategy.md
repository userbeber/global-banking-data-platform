# 01 — Requirements engineering strategy

## 1. Purpose and scope

The requirements baseline translates Stages 1–5 into an implementable and verifiable specification for the Global Banking Group Enterprise Data Platform. It covers the shared platform and seven data products: Global Customer 360, Global Payment Intelligence, Fraud Detection Intelligence, AML Investigation Intelligence, Credit Risk Intelligence, Global Financial Consolidation and Regulatory Reporting.

The platform is local-first and AWS-compatible. Local execution uses synthetic data and resource-bounded workloads. AWS deployment is a future deployment option, not a prerequisite for completing this portfolio implementation.

## 2. Design principles

1. **Business outcome first:** each requirement must support an approved goal, use case, control or operational need.
2. **Testable wording:** requirements use one obligation per statement and observable acceptance evidence.
3. **Single accountable owner:** each requirement has one accountable role, even when several teams contribute.
4. **Data-product thinking:** products have consumers, owners, interfaces, quality expectations, documentation and lifecycle controls.
5. **Secure by design:** least privilege, data minimization, encryption, auditability and privacy controls are designed in, not appended later.
6. **Regional awareness:** jurisdiction, data residency, transfer and retention rules are policy-driven and reviewed by authorized legal/compliance owners.
7. **Evidence over assertion:** targets are proven by repeatable tests; diagrams or design statements alone are not proof.
8. **Right-sized implementation:** laptop demonstrations are explicitly separated from production-scale acceptance.

## 3. Requirement taxonomy

| Type | Prefix | Includes |
|---|---|---|
| Functional | FR | User journeys, business processing, product behavior and workflows. |
| Non-functional | NFR | Performance, scalability, availability, resilience, usability and maintainability. |
| Data | DR | Semantics, identifiers, quality, lineage, retention and reconciliation. |
| Integration | IR | Batch, APIs, CDC, events, contracts, retries and source connectivity. |
| Security / privacy / compliance | SEC | Identity, authorization, encryption, audit, privacy and control evidence. |
| Operations | OPS | Deployment, monitoring, support, backup, recovery and change operations. |

A requirement may have several traceability links, but it must have one primary category and a unique ID.

## 4. Requirement statement template

Use this form:

> **[ID] [Priority] [Requirement statement].** The [system/component] shall [one observable obligation] for [actor/data/product] under [conditions]. Verification: [test/review/inspection] with [pass condition]. Owner: [one accountable role]. Source: [goal/KPI/use case/control].

Avoid vague verbs such as *support*, *handle*, *fast*, *secure*, *user-friendly* or *real-time* unless the measurable behavior is also stated.

## 5. Prioritization

Use MoSCoW: Must, Should, Could and Won't this release. The product owner proposes priority; the accountable business or control owner approves it. Legal, privacy, security and risk obligations require review by the relevant control owner before approval.

## 6. Requirement lifecycle

1. Capture a business or control need.
2. Identify the source goal, KPI, stakeholder and data product.
3. Refine the statement, assumptions, dependencies and exclusions.
4. Identify one accountable owner and verification method.
5. Review cross-domain, security, privacy, architecture and operational impact.
6. Approve and baseline the requirement.
7. Link implementation work, tests, evidence and release.
8. Reassess after change, incident, audit finding or material business change.
9. Retire only with an approved migration or decommissioning decision.

## 7. Scope boundaries

**In scope:** synthetic source systems; batch, API, event and CDC patterns; data lakehouse layers; data contracts; quality; governance; analytical serving; fraud/AML decision support; model features and scores; regulatory reporting datasets; local operations; future AWS mapping.

**Out of scope for this portfolio release:** real customer/payment/cardholder data; live payment execution; autonomous account blocking; production AML filing; actual regulatory submissions; real credit decisions; claims of legal certification; 100-million-record local execution; unrestricted public access to sensitive data.

## 8. Assumptions and dependencies

- The fictional bank has four operating regions: Africa, Europe, North America and Asia-Pacific.
- Source systems and identities are simulated.
- Data product owners and control owners are role-based fictional positions.
- Jurisdiction-specific rules require country-by-country legal/compliance validation before any real deployment.
- Proposed NFR targets are subject to workload tests and formal approval.
- The local developer environment has limited memory; services and test workloads must be run in controlled profiles.

## 9. Governance and approval

The product owner owns business scope and acceptance. The data owner approves meaning, permitted use and quality thresholds. The platform architect approves architectural fit. Security and privacy owners approve relevant controls. Operations approves operability and recovery. A requirement is baseline-approved only when required reviewers have recorded their decision.

## 10. Definition of ready / done

A requirement is **Ready** when it is unambiguous, uniquely identified, prioritized, owned, traceable, dependency-aware and testable. It is **Done** only when implementation is linked, verification passed, evidence is retained, documentation is updated and unresolved exceptions are accepted by an authorized owner.
