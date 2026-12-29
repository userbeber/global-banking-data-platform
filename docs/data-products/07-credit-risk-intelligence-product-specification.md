# 07 — DP-005 Credit Risk Intelligence Product Specification

## Product identity

- **Product ID:** DP-005
- **Name:** Credit Risk Intelligence
- **Domain:** Credit Risk
- **Status:** Defined; implementation pending
- **Proposed criticality:** Tier 1
- **Business owner role:** CRO delegate / Global Head of Credit Risk
- **Data owner role:** Credit Risk Data Owner
- **Steward role:** Credit Risk Data Steward
- **Technical owner role:** Credit Risk Data Product Owner / Risk Data Engineering Lead

## Purpose and consumers

Provide consistent borrower, facility, collateral-reference, repayment, arrears, exposure, risk-grade, and portfolio information to support credit oversight and portfolio analytics. This product supports authorized credit decisions but is not itself a lending approval engine.

## Consumer decisions

- Monitor exposure by borrower, product, legal entity, industry, geography, and currency.
- Identify delinquency, arrears, covenant, and concentration trends.
- Assess portfolio quality and risk grade migration.
- Supply governed feature datasets for approved credit-risk models.
- Reconcile credit exposure with finance and risk reporting views.

## Inputs and upstream dependencies

- Loan Origination System: application, decision, facility, and underwriting attributes.
- Loan Servicing System: balances, repayment schedules, arrears, restructures, and status events.
- Collateral management: collateral type, valuation date, currency, and approved haircut references.
- DP-001 Customer 360: borrower and related-party context with controlled access.
- DP-006 financial data and approved FX/reference rates for reconciled portfolio views.
- Credit policy/risk-grade reference data and model version metadata.

## Output entities and grain

- **Borrower Credit Profile:** one borrower and approved snapshot time.
- **Credit Facility:** one facility/agreement version and effective period.
- **Facility Exposure Snapshot:** one facility, as-of timestamp, currency, and exposure measure.
- **Repayment Event:** one scheduled or actual repayment event.
- **Delinquency Snapshot:** one facility and approved reporting date.
- **Collateral Reference:** one collateral item/version/valuation date, subject to restricted access.
- **Risk Grade History:** one grade assignment event with policy/model version and effective time.

## Published interfaces

- Curated credit exposure and portfolio tables/views.
- Controlled facility/borrower lookup views for authorized risk users.
- Versioned feature datasets for model development and monitoring.

## Quality expectations

- Facility and borrower identifiers are valid and traceable to source systems.
- Exposure measures include currency, as-of time, balance type, and calculation version.
- Repayment schedules and actual cash movements are distinguished.
- Arrears days and delinquency classifications follow an approved, documented rule set.
- Collateral value includes valuation date, source, currency, and applicable status; stale valuations are flagged.
- Exposure totals reconcile to approved source/finance controls within documented tolerance.

## Security and privacy

Credit and affordability attributes are restricted. Apply least privilege, masking/tokenization for analytical consumers, segregation between model development and operational decisions, and audit of sensitive access. Regional residency and permitted use must be respected.

## Product measures

- Credit exposure reconciliation rate.
- Delinquency and arrears data completeness.
- Risk-grade migration coverage and freshness.
- Stale collateral valuation rate.
- Portfolio concentration coverage.
- Consumer and model-feature adoption.

## Draft service hypothesis

Critical facility exposure changes become available within one hour of accepted source receipt, with an approved daily portfolio snapshot. Stage 7 must define precise cut-off, exclusions, and measurement rules.

## Failure behavior and support

If required FX rates or source balances are unavailable, mark translated exposure as incomplete rather than reusing an undocumented stale rate. Publish source freshness and reconciliation status. Credit Risk Data Owner approves business definitions and tolerances; technical owner manages data pipelines and product operations.
