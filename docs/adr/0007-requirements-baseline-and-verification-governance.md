# ADR-0007: Requirements baseline and verification governance

- **Status:** Proposed for project baseline approval
- **Date:** 2026-12-29
- **Decision owners:** Data Platform Product Owner, Enterprise Data Architect
- **Required reviewers:** Domain Data Owners, Security, Privacy/Compliance, Operations, Product Owners

## Context

Stages 1–5 established the bank's goals, KPIs, stakeholder roles, data products and business-value assumptions. The platform now needs a consistent mechanism to translate those inputs into implementation scope and objective release evidence. Requirements scattered across presentations, code comments and tickets would be difficult to trace or audit.

## Decision

Adopt a version-controlled requirements baseline using stable IDs and six requirement families: FR, NFR, DR, IR, SEC and OPS. Each requirement must have one accountable owner, priority, source traceability, measurable statement, verification method and lifecycle status. Requirements are stored in Markdown in this repository and linked to code, tests, contracts, decisions and release evidence.

Use MoSCoW for prioritization. Use separate local-demonstration and production-design targets. Security, privacy and control requirements require appropriate owner review. Proposed numerical targets are not treated as approved service commitments until the relevant owners approve them.

## Options considered

1. **Informal prose only:** rejected because traceability and test coverage are difficult to manage.
2. **Issue tracker only:** useful for workflow, but insufficient as the canonical durable specification without a versioned export and stable identifiers.
3. **Version-controlled requirement documents plus issue/PR references:** selected because the portfolio can show review history, traceability and reproducible baselines while remaining tool-neutral.

## Consequences

### Positive
- Clear linkage from business goals to system behavior and verification.
- Reviewable requirements and change history in Git.
- Explicit distinction between local evidence and production assumptions.
- Easier test planning, impact analysis and interview explanation.

### Trade-offs
- Documentation can become stale unless changes are included in Definition of Done.
- Manual traceability needs CI checks or periodic review as the project grows.
- The portfolio still needs a later machine-readable requirements catalog if automated traceability becomes a priority.

## Controls

- Every Must requirement has owner and verification method.
- Every published product links to applicable requirements and tests.
- Every breaking interface change has approved version/migration treatment.
- Unapproved assumptions are visibly marked.
- A release cannot claim regulatory compliance or production SLO attainment from design documents alone.

## Review trigger

Revisit this ADR when adopting a formal requirements-management tool, changing the product ownership model, introducing live data, entering a regulated production environment, or materially changing release governance.
