# Stage 02 — Acceptance Criteria

Stage 02 is complete when the repository contains reviewed, internally consistent KPI and use-case definitions that can guide requirements, architecture and data-product implementation.

## Business and metric acceptance

- [ ] All eight Stage 01 business goals map to at least one use case, KPI family or platform control.
- [ ] Four banking business domains are represented: fraud/AML, Customer 360, credit risk and financial consolidation.
- [ ] The flagship fraud and AML use case has end-to-end success measures and operational metrics.
- [ ] Every KPI has a stable ID, business purpose, formula, grain, population, exclusions and dimensions.
- [ ] Every KPI defines source of truth, business owner, steward, calculation window and review frequency.
- [ ] Every target is labelled as proposed, baselined or approved; proposed targets are not presented as regulatory requirements.
- [ ] Multi-currency metrics define FX-rate governance and preserve original currency values.
- [ ] Fraud precision/recall metrics define label maturity and treat unresolved alerts correctly.
- [ ] NPL, financial close, filings and other policy-dependent metrics refer to owner-approved jurisdictional definitions.
- [ ] Data platform metrics distinguish pipeline success from data quality and consumer freshness.

## Use-case acceptance

- [ ] Each use case has a trigger, main flow, outputs, owner roles, success measures and failure paths.
- [ ] Event replay, retries and duplicate handling are addressed for streaming use cases.
- [ ] Customer identity resolution includes false-merge controls and human review for uncertain cases.
- [ ] Financial consolidation includes reconciliation, FX, lineage and finance sign-off.
- [ ] Synthetic data and non-production limitations are explicit.

## Repository and engineering acceptance

- [ ] KPI-to-goal/use-case/data-product traceability is documented.
- [ ] KPI governance ADR is added.
- [ ] Documentation has no unresolved whitespace errors.
- [ ] No credentials, real customer data or payment information are added.
- [ ] Stage 02 documents are reviewed before commit and pushed to the public repository.

## Evidence for an interviewer

The candidate can explain a KPI's exact numerator, denominator, grain, time window, source, owner, limitations and business decision; describe how the use case consumes data products; and explain why the proposed target needs baseline and approval rather than arbitrary selection.
