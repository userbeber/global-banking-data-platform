# 01 — Enterprise Data Domain Taxonomy

## Purpose

Define bounded business domains so that data ownership, meaning, access and product responsibilities are explicit. Domain boundaries are based on business capabilities, not on the names of source applications.

## Domain taxonomy

| Domain | Subdomains | Principal entities | Primary data products |
|---|---|---|---|
| Party and Customer | Identity, onboarding, KYC, relationship, segmentation | Party, Customer, CustomerIdentifier, Address reference | Global Customer 360 |
| Accounts and Deposits | Account lifecycle, account-party relationships, balances | Account, AccountPartyRelationship, AccountBalance | Customer 360, Financial Consolidation |
| Payments | Initiation, routing, clearing, settlement, payment events | Payment, PaymentEvent, PaymentInstruction | Payment Intelligence |
| Financial Crime | Fraud signals, screening, AML cases, dispositions | FraudAlert, AMLCase, ScreeningMatch | Fraud Detection, AML Investigation |
| Lending and Credit | Applications, facilities, repayment, exposure | LoanFacility, Repayment, CreditAssessment | Credit Risk Intelligence |
| Finance | General ledger, journals, accounting periods, reconciliation | LedgerJournal, LedgerJournalLine, AccountingPeriod | Financial Consolidation |
| Reference and Market Data | Country, currency, FX rates, legal entity, regulatory codes | Country, Currency, FxRate, ReferenceCode | All governed products |
| Enterprise Analytics | Conformed dimensions, facts, snapshots, semantic definitions | Dimensions, Facts, MetricDefinition | BI, analytics and regulatory reporting |

## Domain boundaries and ownership

- A domain owns business definitions, quality rules, criticality and its authoritative source decisions.
- The central Data Platform team owns shared ingestion/runtime capabilities, engineering standards, catalog integration and platform observability.
- Data Governance defines enterprise policies and resolves cross-domain semantic conflicts.
- A data product owner is accountable for the product outcome; technical implementation ownership does not transfer business accountability.

## Cross-domain entities

Party is the canonical representation of a person or organization. Customer is a banking relationship role associated with a Party. Account is owned by a legal entity and may have multiple parties through effective-dated relationships. A payment references the payer account and customer context; it must not embed an uncontrolled copy of the customer's full identity profile.

## Local implementation scope

The reference PostgreSQL schema implements a subset of Party/Customer, Accounts, Payments, Financial Crime, Lending, Finance and Reference Data. Screening, full KYC workflows, address mastering, loan schedules and regulatory-report-specific schemas remain target extensions.
