# SRC-08 — Approved FX Reference Provider

## Source identity

- **Source ID:** SRC-08
- **Fictional system:** Approved FX Reference Provider (FXP)
- **Assessment status:** Assumed design profile; technical evidence to validate.
- **Business purpose:** Currency pair rates, rate type, fixing time, publication time, provider, quality flags and corrections.

## Data scope

FX rate observation, currency pair, rate type, provider metadata.

## Data structures and semantics

Use ISO currency codes, explicit base/quote convention, rate type, effective timestamp, publication timestamp and provider ID. Preserve original precision and provider payload hash.

## Proposed integration

Proposed: authenticated API polling with bounded retries, caching and immutable response capture.

## Criticality and downstream consumers

- **Criticality:** Tier 2; financial valuation and consolidated reporting dependency.
- **Data products:** DP-006 Financial Consolidation; DP-005 Credit Risk; DP-007 Regulatory Reporting.

## Security, privacy and operational controls

Credentials held outside Git; validate provider terms, rate use rights, outage/fallback and country availability. Never silently substitute an unapproved rate.

## Known assessment risks

Provider corrections, rate-type mismatch, holidays, stale quotes, throttling and inconsistent base/quote convention.

## Onboarding decision

Blocked until provider licence/terms, approved rate hierarchy, fallback policy and rate validation are approved.

## Evidence still required

1. Named business owner, technical owner and data steward.
2. Approved data dictionary, schema and representative synthetic sample.
3. Read-only connectivity test and approved extraction identity.
4. Measured row counts, bytes, change rates, peak rates and historical retention.
5. Profiling output for completeness, validity, uniqueness, consistency and timeliness.
6. Security classification and privacy/purpose approval.
7. Source service window, maintenance, incident and recovery dependencies.
8. Written approval for the selected extraction and replay strategy.

**Evidence rule:** the source profile above is a design hypothesis for the fictional bank. Do not record an assumption as a verified source capability.
