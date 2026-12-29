# 11 — Data Product Lifecycle and Acceptance Standards

## 1. Lifecycle states

1. **Proposed:** consumer problem and expected outcome are recorded.
2. **Qualified:** business owner, data owner, consumers, criticality, and funding/capacity decision are known.
3. **Designed:** grain, interfaces, source dependencies, security, quality, freshness, and support model are documented.
4. **Built:** pipelines, storage, transformations, tests, and observability are implemented.
5. **Validated:** business acceptance, security/privacy review, quality gates, performance evidence, and operational readiness are complete.
6. **Published:** discoverable catalog entry, approved access, versioned interface, and consumer instructions are available.
7. **Operated:** product health, usage, cost, incidents, and consumer feedback are measured.
8. **Deprecated:** replacement path, dates, consumer migration, and support end date are communicated.
9. **Retired:** access and schedules are removed safely, records retained/deleted according to approved policy, and lineage/evidence preserved as required.

## 2. Minimum product definition gate

A product cannot move from Proposed to Designed until it has:

- Business problem, target users, and decisions supported.
- Product ID, name, domain, owner roles, and criticality proposal.
- Business goal and KPI links.
- Primary and secondary consumers.
- Source systems, upstream dependencies, and authoritative-source declarations.
- Entity definitions, grain, identifiers, and time semantics.
- Output interface(s) and intended usage pattern.
- Data classification, purpose, privacy/residency constraints, access roles, and retention-policy owner.
- Quality dimensions and measurable rules.
- Draft freshness/availability expectations and dependency assumptions.
- Failure/degraded-mode behavior and support/escalation path.
- Cost drivers and expected reuse/adoption measure.

## 3. Minimum build and publication gate

Before publication, the implementation must demonstrate:

- Version-controlled code, configuration, and documentation.
- Automated unit, integration, contract, data-quality, security, and regression tests appropriate to the product.
- Data lineage from source to published interface.
- Idempotent processing and documented recovery/replay behavior where event-based.
- Reconciliation evidence for financial/control-critical products.
- Access controls, secrets handling, masking/tokenization, and audit evidence.
- Operational dashboards, alerts, runbooks, and an identified on-call/support role.
- Measured latency/freshness and resource usage for the declared workload profile.
- Consumer acceptance and known limitations.

## 4. Product documentation and catalog metadata

The catalog entry must expose product purpose, owner contacts by role, consumers, classifications, interfaces, schema/contract reference, update frequency, freshness status, lineage, quality results, known limitations, support path, and lifecycle state. Sensitive schema details and case-level attributes must not be exposed to unauthorized catalog users.

## 5. Change and versioning

- Non-breaking additive changes should follow a documented compatibility policy.
- Breaking changes require a new major contract version, impact analysis, consumer notice, migration support, and retirement date for the old interface.
- Data meaning changes require semantic versioning or an equivalent controlled version marker, even when the physical schema is unchanged.
- Backfills and corrections must preserve historical reproducibility and record the correction reason.
- Formal schema evolution and contract validation will be implemented in Stage 12.

## 6. Product SLO and operational review

Product owners propose service objectives; Stage 7 establishes the enterprise SLA/SLO framework and approval process. Operations must report actual measured service, not simply repeat a design target. A product review should cover freshness, availability, quality, data incidents, consumer adoption, cost, capacity, and upcoming changes.

## 7. Retirement requirements

Retirement requires owner approval, consumer inventory, replacement guidance where applicable, migration notice, final extraction/retention assessment, legal hold check, access revocation, schedule shutdown, cost cleanup, lineage preservation, and an auditable closure record.

## 8. Stage 4 exit criteria

Stage 4 is complete when:

- Seven data products have approved purpose and domain boundaries.
- Each has accountable business and technical owner roles.
- Each has named consumer roles/use cases and upstream dependencies.
- Each identifies entities/grain and intended output interfaces.
- Each documents classification, quality, draft service expectations, failure behavior, and product measures.
- Product dependencies are acyclic and access-purpose controlled.
- Product lifecycle and acceptance standards are documented.
- Business owners and data governance representatives accept the portfolio for progression to Stage 5.
