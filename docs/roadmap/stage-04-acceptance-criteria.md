# Stage 4 — Acceptance Criteria: Define Data Products Needed

## Business and portfolio acceptance

- [ ] Seven data products are defined: Customer 360, Payment Intelligence, Fraud Detection Intelligence, AML Investigation Intelligence, Credit Risk Intelligence, Financial Consolidation, and Regulatory Reporting.
- [ ] Each product maps to Stage 1 business goals and Stage 2 KPIs/use cases.
- [ ] Each product has identifiable consumer roles and decisions supported.
- [ ] Each product has business owner, data owner, steward, product owner, and technical owner roles.

## Product design acceptance

- [ ] Each product documents purpose, domain, criticality proposal, sources, dependencies, entities, grain, identifiers, and time semantics.
- [ ] Each product identifies published interface patterns and intended consumers.
- [ ] Each product documents quality expectations, measures, and key failure behavior.
- [ ] Each product documents security classification, permitted purpose, access restrictions, and privacy/residency considerations.
- [ ] Draft freshness hypotheses are explicitly marked unapproved and deferred to Stage 7 for formalization.
- [ ] Product dependencies are documented and contain no circular product dependency.

## Governance and lifecycle acceptance

- [ ] The portfolio uses federated domain ownership with central platform guardrails.
- [ ] The lifecycle covers proposal, design, build, validation, publication, operation, deprecation, and retirement.
- [ ] The catalog requires discoverability, lineage, support, quality status, version, and known limitations.
- [ ] ADR-0005 documents the operating-model decision and alternatives.
- [ ] All data remains synthetic and no claim of production deployment or regulatory certification is made.

## Repository acceptance

- [ ] Stage 4 README is present at repository root.
- [ ] All data-product files are under `docs/data-products/`.
- [ ] ADR-0005 is under `docs/adr/`.
- [ ] This acceptance document is under `docs/roadmap/`.
- [ ] Staged files pass `git diff --cached --check`.
- [ ] A reviewer can trace each product to prior business goals, KPIs, and stakeholder ownership.

## Exit decision

Stage 4 may be accepted when all required criteria are complete or explicitly documented as deferred with an owner and due stage. Business owners and the Data Governance Council approve the portfolio boundaries before Stage 5 business-value quantification.
