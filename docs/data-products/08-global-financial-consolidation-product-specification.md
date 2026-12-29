# 08 — DP-006 Global Financial Consolidation Product Specification

## Product identity

- **Product ID:** DP-006
- **Name:** Global Financial Consolidation
- **Domain:** Finance
- **Status:** Defined; implementation pending
- **Proposed criticality:** Tier 1
- **Business owner role:** CFO / Group Controller delegate
- **Data owner role:** Finance Data Owner
- **Steward role:** Finance Data Steward
- **Technical owner role:** Finance Data Product Owner / Finance Data Engineering Lead

## Purpose and consumers

Provide reconciled, multi-currency financial data across legal entities, business units, and reporting periods. It supports management reporting, treasury and finance analysis, period close, intercompany reconciliation, and controlled input to regulatory reporting.

## Consumer decisions

- Review group and entity performance by reporting period.
- Translate local-currency balances into approved reporting currencies.
- Reconcile sub-ledger and general-ledger activity.
- Identify intercompany breaks, suspense movements, and unexplained variances.
- Produce traceable approved close snapshots.

## Inputs and upstream dependencies

- General Ledger and Finance System: account balances, journals, and close status.
- Sub-ledgers: payments, loans, deposits, fees, and other approved balances.
- Legal entity, chart-of-accounts, cost-centre, and consolidation mappings.
- Approved FX rates with source, rate type, effective date, and approval status.
- DP-002 payment and DP-005 credit products for reconciliation/analysis where appropriate.

## Output entities and grain

- **Ledger Journal Line:** one journal line with account, entity, currency, posting date, and source reference.
- **Account Balance Snapshot:** one entity/account/currency/period/as-of time.
- **FX Translation Result:** one source amount, source currency, target currency, rate type/version, and translation date.
- **Intercompany Balance Pair:** one matched or unmatched entity-counterparty-account-period pair.
- **Reconciliation Result:** one control, source population, target population, period, tolerance, and outcome.
- **Consolidated Financial Snapshot:** one approved group/entity/reporting line/period/currency/version.

## Published interfaces

- Curated finance and consolidation tables/views.
- Controlled period-close snapshots with immutable version identifiers.
- Reconciliation and exception datasets for finance control teams.

## Quality expectations

- Journal debits and credits balance at the defined ledger grain and currency.
- Every amount has currency, sign convention, scale/precision, and reporting period.
- FX rate selection is explicit and reproducible, including rate source/type/date.
- Chart-of-accounts and legal-entity mappings are versioned and effective-dated.
- Intercompany matching status and unresolved differences remain visible.
- Consolidated totals reconcile to approved control totals and adjustment records.
- A closed/approved snapshot is immutable; corrections create a new version with an audit trail.

## Security and controls

Finance records are confidential and subject to segregation of duties. Separate preparer, reviewer, and approver permissions for material adjustments and close sign-off. Audit access, mapping changes, rate overrides, and manual adjustments. Never put real bank financial data in the public portfolio.

## Product measures

- Sub-ledger-to-general-ledger reconciliation rate.
- Percentage of journals balanced and mapped.
- Unresolved intercompany difference amount and age.
- FX translation coverage and rate provenance completeness.
- Close dataset readiness versus approved close calendar.
- Number and value of post-close adjustments.

## Draft service hypothesis

Publish the daily finance dataset after source close and successful reconciliation; preserve approved period-close snapshots. The exact close timetable and availability objective are business-approved requirements to be defined in Stage 7.

## Failure behavior and support

Do not publish a consolidated snapshot as approved if critical controls have failed. Make exceptions and late-source status visible. Finance Data Owner approves account mapping, currency policy, and reconciliation tolerances; technical owner maintains transformations and lineage; authorized Finance control roles approve adjustments and close snapshots.
