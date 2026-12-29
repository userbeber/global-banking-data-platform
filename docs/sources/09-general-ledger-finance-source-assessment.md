# SRC-07 — Group Finance Ledger

## Source identity

- **Source ID:** SRC-07
- **Fictional system:** Group Finance Ledger (GFL)
- **Assessment status:** Assumed design profile; technical evidence to validate.
- **Business purpose:** Journal entries, chart of accounts, legal entities, accounting periods, adjustments, close status and reconciliations.

## Data scope

Journal header/line, account, trial balance, adjustment, reconciliation result.

## Data structures and semantics

Financial grain is journal line; preserve debit/credit amount, transaction currency, functional currency, ledger currency where applicable, exchange rate ID, accounting date, period and legal entity. Use decimal types, never floating point for money.

## Proposed integration

Proposed: controlled batch extracts with file manifest, checksums and control totals; CDC only if finance control owners approve.

## Criticality and downstream consumers

- **Criticality:** Tier 1 during close and regulatory reporting windows.
- **Data products:** DP-006 Financial Consolidation; DP-007 Regulatory Reporting; DP-005 Credit Risk.

## Security, privacy and operational controls

Immutable source extract evidence, restricted journal access, segregation of duties, close-period controls, reproducible restatement and approval history.

## Known assessment risks

Late journals, backdated adjustments, multiple ledgers, FX translation policy and restatement handling.

## Onboarding decision

Blocked until chart-of-accounts mapping, close calendar, control totals and reconciliation tolerances are approved.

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
