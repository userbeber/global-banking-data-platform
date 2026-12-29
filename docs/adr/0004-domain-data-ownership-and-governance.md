# ADR-0004 — Federated Domain Data Ownership with Central Enterprise Guardrails

- **Status:** Proposed
- **Date:** 2026-12-29
- **Decision owners:** CDO / Data Governance Council (proposed)
- **Related stages:** Stage 1 — Business Goals; Stage 2 — KPIs and Use Cases; Stage 3 — Stakeholders and Ownership

## Context

The Global Banking Group operates across four regions and multiple banking domains. Its platform must support cross-border payment fraud detection and AML, Customer 360, credit risk, and financial consolidation. Each domain has specialist semantics, source systems, quality risks, and regulatory or privacy constraints. A single central team cannot safely own every business definition, while uncoordinated domain autonomy would create inconsistent identifiers, metrics, access patterns, and data contracts.

## Decision

Adopt federated domain data ownership with centrally governed enterprise standards.

1. Each domain appoints an accountable Data Owner and operational Data Steward.
2. Each data product appoints a Data Product Owner and technical service owner.
3. The CDO-led Data Governance Council defines common policy, enterprise metadata standards, CDE approach, cross-domain definitions, and dispute resolution.
4. The platform team provides standardized technical capabilities and enforces approved controls.
5. Regional Privacy, Legal, Compliance, Security, Risk, and MRM specialists retain their mandated control and approval responsibilities.
6. Internal Audit remains independent from control design and operation.
7. Data sharing and cross-region processing require purpose, classification, legal-entity scope, and relevant control review; the existence of a global platform does not imply unrestricted replication.

## Options considered

### Option A — Fully centralized data ownership

A central team owns definitions, quality, and access decisions for all domains.

**Rejected:** domain context is too specialized; central approvals become a bottleneck; business accountability may be weakened.

### Option B — Fully decentralized domain ownership

Each domain independently defines standards, controls, and technical patterns.

**Rejected:** creates inconsistent enterprise definitions, duplicated controls, fragmented lineage, and cross-domain integration risk.

### Option C — Federated domain ownership with central guardrails

Domains own business meaning and quality outcomes while central governance defines shared standards and arbitration.

**Selected:** balances domain expertise with interoperability and enterprise risk control.

## Consequences

### Positive

- Business accountability is explicit and close to domain expertise.
- Shared definitions and controls can be standardized without centralizing every operational task.
- Ownership can be traced to data products, quality rules, and access decisions.
- Regional control reviews can be embedded in the operating model.

### Negative / trade-offs

- Requires trained Data Owners and Stewards in every domain and region.
- Cross-domain disputes need a functioning council and decision log.
- The central Data Office must monitor adoption and exceptions without becoming a bottleneck.
- RACI and delegated authority must be mapped to real legal entities and job roles before production.

## Risks and mitigations

| Risk | Mitigation |
|---|---|
| Nominal owner with no delegated authority | Record appointment, scope, alternate, authority, and periodic confirmation |
| Conflicting regional obligations | Require regional Legal/Privacy and Compliance assessment before relevant processing |
| Data Owner approves but controls are not implemented | Separate business approval from technical enforcement and retain evidence |
| Council decisions become slow | Define decision thresholds, delegated authority, service targets, and escalation |
| Internal Audit independence is compromised | Keep audit outside first-line design and operation; preserve independent reporting |

## Validation

Validate the decision through the Stage 3 acceptance criteria, named stakeholder appointments, approved committee charters, and traceability of every critical data product to business, domain, technical, and control owners.
