# SRC-03 — Customer Relationship Platform

## Source identity

- **Source ID:** SRC-03
- **Fictional system:** Customer Relationship Platform (CRP)
- **Assessment status:** Assumed design profile; technical evidence to validate.
- **Business purpose:** Customer profiles, addresses, contacts, relationship roles, consent/preferences and servicing interactions.

## Data scope

Party, customer profile, address, contact point, relationship, consent record.

## Data structures and semantics

Separate party identity from customer relationship and account relationship. Preserve source customer ID, legal entity, country, effective dates and survivorship/provenance. Do not assume one global ID already exists.

## Proposed integration

Proposed: API for bounded queries and incremental batch export; CDC only if supported and approved.

## Criticality and downstream consumers

- **Criticality:** Tier 2; high privacy sensitivity.
- **Data products:** DP-001 Customer 360; DP-003 Fraud Intelligence; DP-004 AML Intelligence; DP-005 Credit Risk; DP-007 Reporting.

## Security, privacy and operational controls

Minimize fields; purpose-limit use; apply country/region residency rules; track consent effective time and source; restrict direct identifiers in broad analytics.

## Known assessment risks

Duplicate customer identities, stale contact details, consent conflicts, address formats and varying country semantics.

## Onboarding decision

Blocked until privacy purpose, lawful access, identifier strategy and consent interpretation are approved.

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
