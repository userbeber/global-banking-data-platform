# SRC-09 — Enterprise Reference Registry

## Source identity

- **Source ID:** SRC-09
- **Fictional system:** Enterprise Reference Registry (ERR)
- **Assessment status:** Assumed design profile; technical evidence to validate.
- **Business purpose:** Countries, currencies, legal entities, business calendars, time zones, payment codes, regulatory codes and hierarchies.

## Data scope

Reference code, reference set, hierarchy, mapping, effective-dated version.

## Data structures and semantics

Reference code must include domain, source system, effective-from/to, version, status and steward. Never overwrite historical code meaning.

## Proposed integration

Proposed: versioned API or signed/controlled file release; publish change events after steward approval.

## Criticality and downstream consumers

- **Criticality:** Tier 2; shared dependency for all products.
- **Data products:** All seven data products, especially DP-001, DP-002, DP-005, DP-006 and DP-007.

## Security, privacy and operational controls

Reference changes require maker-checker approval, provenance, effective date and impact analysis; distinguish official reference sources from bank-owned mappings.

## Known assessment risks

Conflicting country codes, currency changes, legal entity hierarchy changes, calendar updates and local mapping divergence.

## Onboarding decision

Blocked until domain stewards, release process and effective-date policy are assigned.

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
