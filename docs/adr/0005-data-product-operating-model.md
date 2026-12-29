# ADR-0005 — Federated Domain-Owned Data Product Portfolio

- **Status:** Proposed for Stage 4 approval
- **Date:** 2026-12-29
- **Decision owners:** Chief Data Officer delegate, Domain Data Owners, Data Governance Council

## Context

The Global Banking Group has multiple business domains and cross-domain consumers. Customer, payment, fraud, AML, credit, finance, and regulatory reporting data must be reused without creating uncontrolled duplication, inconsistent definitions, or unrestricted access to sensitive attributes.

## Decision

Adopt seven domain-aligned data products with federated business/data ownership and central enterprise platform guardrails:

1. Global Customer 360
2. Global Payment Intelligence
3. Fraud Detection Intelligence
4. AML Investigation Intelligence
5. Credit Risk Intelligence
6. Global Financial Consolidation
7. Regulatory Reporting Data Product

Each product has a business owner, data owner, steward, product owner, technical owner, documented consumers, interfaces, quality requirements, security classification, and lifecycle state. Shared identifiers, reference data, lineage, catalog, security integration, CI/CD, and observability are provided through common platform capabilities.

## Alternatives considered

### Alternative A — Centralized enterprise data team owns all semantics

Rejected because central engineering alone cannot be the accountable authority for domain meaning, business acceptance, and permitted use across all banking domains. It can also become a bottleneck.

### Alternative B — Fully independent domain platforms

Rejected because it encourages duplicate ingestion, incompatible identifiers, inconsistent controls, and expensive operations. It weakens cross-domain traceability for payment, AML, finance, and regulatory use cases.

### Alternative C — Federated domain products with central guardrails

Selected because it preserves domain accountability while standardizing platform capabilities, security, metadata, identifiers, and interoperability.

## Consequences

### Positive

- Clear accountability for product meaning and business outcomes.
- Reusable, discoverable interfaces for multiple consumers.
- Common governance and security controls.
- Better traceability from business goals to data products and KPIs.
- Product lifecycle and service expectations can be measured.

### Trade-offs and risks

- Requires strong cross-domain governance and escalation.
- Shared entity definitions and reference mappings need stewardship.
- Product teams must invest in documentation, compatibility, and consumer support.
- Central platform guardrails must remain enabling rather than becoming a central delivery bottleneck.

## Guardrails

- No product is published without owner roles, consumers, quality rules, security classification, and support path.
- No consumer receives attributes without an approved business purpose and access policy.
- No circular product dependencies.
- No proposed freshness/availability hypothesis is presented as an approved SLO without Stage 7 approval and measurement evidence.
- No local test is represented as proof of production AWS deployment.

## Review triggers

Revisit this ADR if product boundaries create duplicated authoritative data, unclear ownership, unacceptable cross-domain coupling, security/privacy conflicts, or disproportionate operating cost.
