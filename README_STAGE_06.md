# Stage 06 — Define Business and Technical Requirements

## Purpose

This stage converts the approved business goals, KPIs, stakeholder accountabilities, data-product specifications and business-value assumptions from Stages 1–5 into testable requirements. Requirements are the bridge between business intent and architecture, implementation, testing and operations.

## Package contents

- `docs/requirements/01-requirements-engineering-strategy.md` — scope, requirement taxonomy, IDs, priorities and lifecycle.
- `docs/requirements/02-functional-requirements.md` — business capabilities and observable system behavior.
- `docs/requirements/03-non-functional-requirements.md` — measurable performance, availability, scalability, resilience and usability targets.
- `docs/requirements/04-data-requirements-and-quality.md` — data semantics, quality, lifecycle, lineage and reconciliation.
- `docs/requirements/05-integration-api-and-event-requirements.md` — source integration, API, CDC, batch and event contracts.
- `docs/requirements/06-security-privacy-and-compliance-requirements.md` — identity, access, encryption, privacy and control evidence.
- `docs/requirements/07-operational-and-recovery-requirements.md` — deployment, observability, backup, recovery and support.
- `docs/requirements/08-requirements-traceability-matrix.md` — traceability from goals to requirements, products and verification.
- `docs/requirements/09-acceptance-and-verification-plan.md` — test levels, evidence and release gates.
- `docs/requirements/10-requirements-change-control.md` — change governance, impact analysis and baselining.
- `docs/requirements/README.md` — navigation and requirement conventions.
- `docs/adr/0007-requirements-baseline-and-verification-governance.md` — architecture decision record.
- `docs/roadmap/stage-06-acceptance-criteria.md` — Stage 6 completion checklist.

## Installation

From the repository root, extract the ZIP into a temporary directory and copy the supplied `docs` tree into the existing `docs` folder. The assistant's delivery message provides commands adapted to the established WSL2 workflow.

## Important interpretation

This is a portfolio reference design for a fictional international bank using synthetic data. It is not a statement of actual bank policy or legal advice. Regulatory references identify control themes to be assessed by qualified compliance and legal owners; they do not certify compliance. Numerical NFR values are proposed engineering targets to be validated through workload testing and stakeholder approval. They are not universal regulatory limits or proof of production capability.

The 100-million-transactions-per-day figure is an architectural scale scenario. It is not a requirement that the developer's laptop generate or persist that volume. Local tests must use bounded datasets, and results must report the actual hardware, workload, duration and measured outcome.
