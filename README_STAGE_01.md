# Stage 1 package — Define complex business goals

This package adds the business strategy foundation for the fictional Global Banking Group Enterprise Data Platform.

## Installation

Extract this ZIP archive into the root of your existing repository:

`~/projects/global-banking-data-platform`

Allow the archive to merge the existing `docs/` directory. It adds files under `docs/business/`, adds ADR `0002`, and adds Stage 1 acceptance criteria. It does not replace the repository's root README or existing files.

## Files added

- `docs/business/README.md` — navigation and document purpose.
- `docs/business/01-enterprise-business-goals.md` — enterprise mission, goal hierarchy and strategic design.
- `docs/business/02-business-context-and-problem-landscape.md` — operating context, problem hypotheses and target-state outcomes.
- `docs/business/03-strategic-goal-register.md` — traceable business goal register.
- `docs/business/04-goal-to-capability-traceability.md` — objective-to-capability and use-case traceability.
- `docs/business/05-assumptions-constraints-and-risks.md` — assumptions, constraints, risks and decisions to validate.
- `docs/adr/0002-business-priorities-and-goal-architecture.md` — architecture decision record for business priorities.
- `docs/roadmap/stage-01-acceptance-criteria.md` — completion checklist and evidence expected.

## Important modeling rule

The 50 million customers, 100 million accounts, four operating regions and 100 million daily transactions are fictional enterprise planning assumptions. The transaction figure is an architectural scale target, not a claim that the local laptop will process that volume. Baselines and numeric KPI targets are deliberately deferred to Stage 2.
