# Stage 8 — Assess Enterprise Banking Data Sources

## Purpose

This stage identifies, profiles and assesses the source systems that will feed the Global Banking Group Enterprise Data Platform. It converts the business goals, KPIs, data-product specifications, requirements and service objectives from Stages 1–7 into a controlled source-onboarding baseline.

## Scope

The fictional bank operates across Africa, Europe, North America and Asia-Pacific. All source systems and records are simulated. No real bank, customer, account, payment or employee data may be used.

The source landscape includes:

1. Core Banking System (CBS)
2. Payment Processing System
3. Customer Relationship Management (CRM)
4. Fraud Detection System
5. Anti-Money Laundering (AML) / Transaction Monitoring System
6. Loan Origination and Credit Risk System
7. General Ledger and Finance System
8. External Foreign Exchange (FX) Rate Service
9. Customer, country, currency and regulatory reference data

## Installation

From the repository root, extract the archive and copy its `docs` directory into the existing repository. See the installation commands supplied in the conversation accompanying this package.

## Important modelling rules

- Every system name, data volume, refresh interval, API, CDC capability and owner in this package is a fictional planning assumption unless explicitly labelled as a target or a verification requirement.
- Do not claim a source integration is live until a connection test and source-owner approval have been evidenced.
- Do not use real personal, payment-card, banking or suspicious-activity data. Use synthetic data only.
- A source-system assessment is not a data contract. The source owner must approve the contract and change-notification process before production onboarding.
- Distinguish source-of-record ownership from the owner of a downstream data product.
- Record source event time, ingestion time, processing time, source identifier and correlation identifier wherever applicable.
- Preserve financial precision, source currency, effective time, business date, legal entity and country context.
- Treat AML case details, fraud investigations, identity data and payment credentials as restricted data.

## Local execution boundary

The target enterprise profile is intentionally much larger than the local demonstration. The architecture may describe a bank with up to 50 million customers, 100 million accounts and 100 million daily transactions, but the local WSL2 implementation must use configurable synthetic samples and bounded workloads. Never describe a laptop benchmark as proof of global production capacity.

## Acceptance

See `docs/roadmap/stage-08-acceptance-criteria.md`. Stage 8 is accepted when every source has an owner, classification, interface assessment, volume and velocity estimate, quality baseline, risk record, proposed ingestion pattern and explicit onboarding decision or blocking action.
