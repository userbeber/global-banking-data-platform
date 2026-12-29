# ADR-0003 — KPI Definitions and Measurement Governance

- **Status:** Proposed
- **Date:** 2026-12-29
- **Decision owners:** Group Data Governance Lead, domain KPI owners, Finance and Risk delegates

## Context

The Global Banking Group operates across multiple regions and business domains. KPI values can become misleading when teams use different denominators, event windows, FX rates, classifications, identity rules or label-maturity assumptions. The platform must support consistent executive reporting while preserving domain-specific definitions and regional restrictions.

## Decision

1. Every KPI is governed by a versioned metric contract with an accountable business owner and steward.
2. Metric definitions include formula, grain, population, exclusions, dimensions, time semantics, source of truth, target, quality controls and limitations.
3. Business event time, processing time and accounting-effective time remain distinct.
4. Monetary KPIs retain original currency and use explicitly approved FX conversion policies for aggregation.
5. Fraud/AML evaluation excludes unresolved outcomes from precision denominators and documents incomplete ground truth for recall.
6. Targets in this portfolio are proposed pilot objectives. Production targets require owner approval and baseline evidence.
7. Metric changes are versioned and historical values remain interpretable under the version in effect at calculation time.
8. KPI publication is gated by data quality, freshness, lineage and role-based access controls.

## Alternatives considered

### Allow each report to define its own KPI
Rejected because results become inconsistent, hard to audit and difficult to reconcile.

### Centralize every business definition in one technical team
Rejected because technical teams should implement definitions, while accountable business functions own business meaning, policy and risk appetite.

### Use one global target for every country and product
Rejected because portfolios, jurisdictional definitions, business calendars, regulations and risk profiles differ.

## Consequences

- Metric contracts and stewardship add design and maintenance work but improve trust and auditability.
- Regional and legal-entity dimensions must be modeled explicitly.
- Dashboards must surface denominator, freshness and quality context.
- Changes to metrics require versioning and controlled impact assessment.
- Production targets remain subject to business, risk, legal, compliance and finance approval.

## Follow-up

Define owners and RACI in Stage 03, requirements and non-functional expectations in Stage 06, SLIs/SLOs/RTO/RPO in Stage 07, and physical metric storage/serving design in later architecture and implementation stages.
