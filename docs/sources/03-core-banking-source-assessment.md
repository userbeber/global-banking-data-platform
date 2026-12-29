# SRC-01 — Global Core Banking

## Source identity

- **Source ID:** SRC-01
- **Fictional system:** Global Core Banking (GCB)
- **Assessment status:** Assumed design profile; technical evidence to validate.
- **Business purpose:** Customer-party links, accounts, account status, product codes, postings, balance snapshots and account ownership.

## Data scope

Customer, account, account-party relationship, posting, balance snapshot.

## Data structures and semantics

Primary keys must be stable within legal entity; account identifiers should be tokenized or synthetic in the portfolio. A posting must carry amount, currency, debit/credit indicator, booking time, value date, legal entity and reversal/reference link.

## Proposed integration

Proposed: CDC through a read replica or transactional outbox; daily control-total and balance snapshots for reconciliation. Actual CDC support and replica permissions are to validate.

## Criticality and downstream consumers

- **Criticality:** Tier 1; drives balances and customer-account relationships.
- **Data products:** DP-001 Customer 360; DP-002 Payment Intelligence; DP-006 Financial Consolidation; DP-007 Regulatory Reporting.

## Security, privacy and operational controls

No source writes from the analytics platform; protect OLTP workload; reconcile posting totals and balances; preserve correction/reversal history; restrict identity and account data.

## Known assessment risks

Unknown CDC support, point-in-time balance semantics, global account key collisions, multi-entity posting conventions.

## Onboarding decision

Blocked until owner access, extraction route, key definition and financial reconciliation controls are approved.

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
