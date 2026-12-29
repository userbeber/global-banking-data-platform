# SRC-02 — Global Payments Hub

## Source identity

- **Source ID:** SRC-02
- **Fictional system:** Global Payments Hub (GPH)
- **Assessment status:** Assumed design profile; technical evidence to validate.
- **Business purpose:** Payment initiation, authorization, routing, screening status, execution, settlement, rejection, return and fee events.

## Data scope

Payment instruction, payment lifecycle event, settlement, return, fee and counterparty reference.

## Data structures and semantics

Use immutable payment ID plus event ID; deduplicate by source event ID; preserve original event time, received time, status sequence, source country, legal entity, amount and currency. Model retries and reversals explicitly.

## Proposed integration

Proposed: event stream/outbox for lifecycle events; API or batch reconciliation for missing/late events and settlement totals.

## Criticality and downstream consumers

- **Criticality:** Tier 1; flagship fraud and cross-border payment flow.
- **Data products:** DP-002 Payment Intelligence; DP-003 Fraud Intelligence; DP-004 AML Intelligence; DP-006 Finance; DP-007 Regulatory Reporting.

## Security, privacy and operational controls

Exactly-once end-to-end delivery must not be assumed. Design idempotent processing, replay, deduplication, ordering policy and reconciliation. Do not store PAN or authentication secrets in analytics payloads.

## Known assessment risks

Out-of-order statuses, duplicated events, late settlement, partial failure, cross-border time zones and inconsistent identifiers.

## Onboarding decision

Blocked until event semantics, replay permissions, PII/card-data filtering and source-to-settlement reconciliation are approved.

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
