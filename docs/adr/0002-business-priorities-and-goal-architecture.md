# ADR 0002 — Business priorities and goal architecture

- **Status:** Accepted for portfolio simulation
- **Date:** 2026-12-29
- **Decision owners:** Fictional executive and platform steering group; roles will be defined in Stage 3
- **Related goals:** BG-01 through BG-08

## Context

Global Banking Group requires a shared enterprise data platform to support financial-crime analytics, customer understanding, credit-risk analysis and finance consolidation across four operating regions. The project must run locally without an AWS account, use only synthetic data and remain achievable on a development machine with constrained memory.

A platform organized around individual tools or isolated use cases would create duplicated integration patterns and inconsistent governance. A platform that attempts all business use cases at equal depth from the beginning would increase delivery risk and make it harder to demonstrate one complete, testable business outcome.

## Decision

1. Establish one governed, reusable enterprise data foundation for all four use cases.
2. Prioritize cross-border payment fraud detection and AML as the flagship end-to-end implementation.
3. Treat Customer 360, credit-risk analytics and financial consolidation as strategic extensions that reuse shared data, contracts, controls and operational capabilities.
4. Treat data trust, privacy/regional handling, platform reliability and cost awareness as cross-cutting goals, not optional add-ons.
5. Develop locally first using synthetic data. Document AWS target mappings separately and do not claim AWS deployment until it is actually executed and verified.
6. Use the 100-million-transactions-per-day figure as a fictional architecture target. Publish only measured local throughput as test evidence.

## Consequences

### Positive

- A complete flagship use case can demonstrate business-to-data-to-operations traceability.
- Shared foundations create a credible path to multiple data products and domains.
- Cross-cutting privacy, governance and reliability concerns are considered early.
- Local development has a clear boundary and avoids mandatory cloud cost.

### Negative / trade-offs

- The flagship use case may receive deeper implementation than the other three use cases during early phases.
- Local service equivalents will not prove identical behavior to managed AWS services.
- Large-scale architecture targets require separate workload modeling and cannot be validated by the laptop alone.
- Regional compliance scenarios will be simplified educational representations, not legal determinations.

## Alternatives considered

### Alternative A — Build four separate use-case platforms

Rejected because it duplicates ingestion, governance, identity, security and operational capabilities and fails to demonstrate an enterprise shared foundation.

### Alternative B — Build a generic data lake before selecting a business priority

Rejected because infrastructure-first delivery can produce technology without a clear business outcome or acceptance evidence.

### Alternative C — Implement all four use cases at equal depth in the first release

Rejected because it spreads limited development time and local compute across too many paths before one complete end-to-end workflow is proven.

## Revisit conditions

Revisit this decision if the user changes the portfolio objective, local resource limits materially change, the simulated bank's business priorities change, or new evidence shows that the selected flagship scope is not achievable with the available development environment.
