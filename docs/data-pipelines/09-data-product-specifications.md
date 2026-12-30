# 09 — Seven Data-Product Specifications

Each product must have an accountable business owner and technical product owner assigned through the Stage 3 stakeholder/ownership process. Role names below describe the required accountability; they are not invented employee assignments. Exact numerical freshness/SLO targets must be copied from the approved Stage 7 service objectives and product-level agreements.

| Product | Business purpose | Logical grain | Primary consumers | Main upstream domains | Delivery pattern |
|---|---|---|---|---|---|
| Customer 360 | Trusted, historized customer relationship view | Customer × as-of snapshot, with linked account relationships | Relationship teams, service, risk, compliance (role-based) | Customer, KYC, account, product, interaction | Daily snapshot plus governed query |
| Payment Intelligence | Lifecycle, volume, channel, geography and settlement analytics | One payment event; aggregates by agreed business dimensions/time | Payments operations, finance, analytics | Payment initiation, status, settlement, FX/reference | Event-fed Silver plus batch/stream Gold |
| Fraud Detection Intelligence | Timely risk signals and explainable alert context | Payment/event × feature evaluation or alert | Fraud operations, approved decision services | Payment, customer/account context, channel/device signals, approved risk lists | Streaming features/alerts plus analytical history |
| AML Investigation Intelligence | Prioritized investigation context and traceable activity | Alert/case × subject/activity relationship | AML investigators, compliance | Payment, customer/KYC, counterparty, risk alerts, case management | Event-triggered feed plus case snapshots |
| Credit Risk Intelligence | Borrower/portfolio exposure, performance and risk features | Facility/account × as-of date; portfolio aggregate | Credit risk, finance, approved model consumers | Customer, facility, repayment, collateral, bureau/reference | Scheduled batch and governed feature outputs |
| Global Financial Consolidation | Reconciled regional financial position | Ledger account × entity × accounting period/currency | Group finance, controllers, audit | Posted journals, chart of accounts, entity hierarchy, FX | Close-oriented batch with strict control gates |
| Regulatory Reporting | Controlled jurisdiction-specific regulatory facts | Report line × legal entity × reporting period | Regulatory reporting, compliance, audit | Customer, account, payment, credit, ledger, reference | Deadline-bound batch and certified extracts |

## Product contract minimum

Each published product must declare: product ID and version; business definition; owner and steward roles; schema; grain; keys; classifications; lineage; freshness and availability objective; quality rules; consumer access method; support route; change/deprecation policy; and certification state.

## Cross-product constraints

- Customer 360 must not become an unrestricted copy of all source PII.
- Payment Intelligence metrics must distinguish initiation, processing, settlement, reversal and failure states.
- Fraud and AML outputs are risk signals for approved workflows, not proof of wrongdoing.
- Credit outputs must state as-of date and model/feature version where relevant.
- Consolidation must preserve entity, ledger, period, currency and FX basis.
- Regulatory products require jurisdiction-specific definitions, lineage, reproducibility and controlled correction workflows.
