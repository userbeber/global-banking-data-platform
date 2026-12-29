# ADR-0008 — Service Tiering, SLOs and Recovery Objectives

- **Status:** Proposed
- **Date:** 2026-12-29
- **Decision owners:** Business Service Owners, Technical Service Owners, Platform Operations, Risk/Compliance

## Context

The banking data platform supports workloads with different business criticality, freshness needs and recovery costs. A single availability or recovery objective for all products would be both misleading and economically inefficient.

## Decision

1. Adopt a service catalog with Tier 1, Tier 2 and Tier 3 classes.
2. Define product-specific SLIs and SLOs for availability, freshness, completeness, batch timeliness and correctness.
3. Keep payment authorization and core-ledger execution outside the analytics platform's service commitment.
4. Define proposed RTO/RPO by service tier and validate feasibility through dependency analysis and timed recovery exercises.
5. Use error budgets to guide release risk and reliability investment.
6. Treat proposed values as design hypotheses until owners formally approve them.
7. Report local WSL2 test evidence separately from production cloud resilience evidence.

## Alternatives considered

- One common SLO for every product: rejected because business impact and workloads differ.
- Maximum availability target for every workload: rejected because reliability has a cost and some workloads can tolerate scheduled batch windows.
- RTO/RPO derived only from backup frequency: rejected because restore, replay, validation and consumer acceptance determine actual recovery.
- Claim multi-region resilience from local Docker tests: rejected because a single local environment cannot evidence independent region failure.

## Consequences

Service owners must maintain service catalog entries, measurement definitions, runbooks and approval records. Platform engineering must instrument product-level outcomes and retain recovery evidence. Some proposed objectives may require more infrastructure and support cost than the local portfolio profile can provide.

## Revisit when

A product enters a payment decision path, a business impact analysis changes, a new regulatory deadline is identified, a dependency changes its tier, or recovery exercises show that the proposed RTO/RPO cannot be met.
