# 01 — Data Product Strategy and Design Principles

## 1. Purpose

The Global Banking Group needs a portfolio of trusted, discoverable, reusable data products that serve cross-border payments, fraud and AML, customer intelligence, credit risk, finance, and regulatory reporting. A data product is a supported data capability with a defined consumer, accountable owner, documented interface, quality expectations, security classification, operational support model, and measurable outcome.

A data product is not merely a database table, dashboard, ETL job, Kafka topic, or machine-learning model. Those may be components of a product, but none alone establishes product accountability or consumer value.

## 2. Product principles

1. **Consumer-first:** define the decisions and workflows the product enables before selecting storage or processing technology.
2. **Domain accountability:** the relevant business domain owns meaning, acceptable use, and quality outcomes; platform teams provide shared capabilities and guardrails.
3. **Contracted interfaces:** publish stable, documented interfaces and communicate breaking changes. Stage 12 will define the formal contracts and schema evolution policy.
4. **Security and privacy by design:** minimize personal data, tokenize or mask sensitive identifiers, enforce purpose-based access, and respect regional residency constraints.
5. **Observable quality:** measure completeness, validity, uniqueness, consistency, timeliness, and reconciliation where applicable.
6. **Interoperability:** use canonical identifiers, reference data, explicit units, ISO currency codes, UTC timestamps plus source event time, and documented country/region semantics.
7. **Reusability with controlled semantics:** reuse shared entities and definitions without hiding material differences between domains or jurisdictions.
8. **Lifecycle accountability:** assign owners for design, publication, support, versioning, incident response, and retirement.
9. **Evidence over claims:** distinguish proposed targets from measured results and local test evidence from AWS deployment evidence.
10. **Cost-aware design:** select the simplest architecture that satisfies agreed consumer needs and risk controls.

## 3. Product building blocks

Each product definition must identify:

- Product ID, name, purpose, status, domain, and criticality.
- Business owner, data owner, data steward, technical owner, and support contact role.
- Primary consumers, use cases, and decisions supported.
- Authoritative source systems and upstream data products.
- Data entities, grain, identifiers, event-time semantics, and geographic scope.
- Published interfaces: curated tables/views, files, APIs, event streams, or controlled extracts.
- Data classification, permitted purposes, access model, residency, retention, and masking.
- Quality rules, freshness expectations, reconciliation controls, and known limitations.
- Operational expectations, dependencies, failure behavior, and escalation route.
- Product KPIs, adoption measures, and acceptance criteria.

## 4. Portfolio operating model

Use a **federated domain ownership model with central platform guardrails**:

- Domain business owners are accountable for meaning, policy decisions, and product outcomes.
- Data owners approve access and acceptable use for their domain data.
- Data stewards maintain definitions, quality rules, reference mappings, and issue triage.
- Data product owners coordinate the product roadmap, consumer needs, and lifecycle.
- Domain data engineers implement ingestion, transformation, publication, tests, and observability.
- The central data platform team provides shared ingestion, storage, catalog, orchestration, security integration, CI/CD, and monitoring patterns.
- The Data Governance Council resolves cross-domain standards and ownership disputes.
- Security, Privacy, Compliance, Model Risk, and Internal Audit provide independent controls and challenge within their mandates.

## 5. Product criticality

- **Tier 0 — Critical decision/financial control:** failure can materially affect payment control, fraud/AML operations, or regulated reporting. Requires approved resilience, access, reconciliation, and incident requirements.
- **Tier 1 — Important business operations:** supports material customer, credit, finance, or risk decisions. Requires explicit freshness, quality, and support expectations.
- **Tier 2 — Analytical/management support:** informs trend analysis and planning; consumers must understand freshness and completeness limitations.

Provisional tiers appear in the catalog and must be confirmed by risk owners during requirements and SLA stages.

## 6. Interface types

A product may publish one or more interfaces:

- **Streaming events:** for time-sensitive payment and risk signals.
- **Curated analytical tables/views:** for governed analytics and BI.
- **APIs:** for bounded operational lookup or controlled application consumption.
- **Feature datasets:** for reproducible model training and inference, with model governance.
- **Regulatory extracts:** immutable, controlled, reconciled snapshots with lineage and approval evidence.

Do not expose raw source tables as a product without semantic ownership, quality controls, security classification, and consumer documentation.

## 7. Explicit exclusions

Stage 4 does not implement pipelines, select final physical table layouts, approve regulatory interpretations, certify AML effectiveness, establish formal legal retention periods, or promise production SLOs. These are addressed by later stages and by the bank's authorized legal, compliance, security, and risk functions.

## 8. Link to preceding stages

- Stage 1 goals: BG-01 to BG-08.
- Stage 2: executive, fraud/AML, customer, credit, finance, platform, quality, and FinOps KPIs plus business use cases.
- Stage 3: stakeholder register, RACI, data ownership, stewardship, governance committees, and escalation.

Every product in the catalog must map to at least one business goal, KPI, accountable owner, and consumer use case.
