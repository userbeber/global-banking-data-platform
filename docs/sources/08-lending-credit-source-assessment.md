# SRC-06 — Lending and Credit Platform

## Source identity

- **Source ID:** SRC-06
- **Fictional system:** Lending and Credit Platform (LCP)
- **Assessment status:** Assumed design profile; technical evidence to validate.
- **Business purpose:** Loan applications, borrower links, facilities, limits, repayment schedules, balances, arrears, collateral references and risk grades.

## Data scope

Application, borrower-facility link, facility, repayment, arrears status, credit decision.

## Data structures and semantics

Preserve facility ID, borrower role, legal entity, currency, origination date, maturity, effective-dated risk grade and repayment schedule version. Distinguish contractual, accounting and risk balances.

## Proposed integration

Proposed: CDC/API for operational changes plus daily snapshots and control totals.

## Criticality and downstream consumers

- **Criticality:** Tier 2; risk reporting and portfolio decisions.
- **Data products:** DP-005 Credit Risk; DP-001 Customer 360; DP-006 Finance; DP-007 Regulatory Reporting.

## Security, privacy and operational controls

Restrict borrower financial and identity data; explain model features; reconcile facility exposure to finance/ledger definitions.

## Known assessment risks

Different exposure definitions, schedule amendments, restructures, defaults and collateral valuation timing.

## Onboarding decision

Blocked until risk/finance definitions and borrower linkage rules are agreed.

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
