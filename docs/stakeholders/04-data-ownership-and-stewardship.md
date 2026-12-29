# 04 — Data Ownership and Stewardship Model

## 1. Purpose

Establish explicit business accountability for data across its lifecycle: creation, capture, ingestion, transformation, sharing, consumption, archival, and deletion. Ownership is assigned to roles and domains, not to a storage bucket, table, pipeline, or technology team.

## 2. Ownership vocabulary

| Concept | Accountable for | Not equivalent to |
|---|---|---|
| Business Data Owner | Meaning, business rules, critical data elements, quality outcomes, permitted business use, and business-side access approval within authority | The engineer who stores the data |
| Data Product Owner | Product purpose, user outcomes, backlog, documentation, product SLOs, and acceptance | Sole owner of every source field in the product |
| Data Steward | Operational definitions, metadata, quality monitoring, issue triage, glossary and lineage maintenance | Final business risk acceptance |
| Source System Owner | Source application, source data generation, availability, schema notifications, and source-side remediation | Owner of all downstream transformations |
| Data Custodian | Technical handling, access implementation, backup, encryption, platform operation, and evidence | Authority to choose a new business purpose |
| Platform Owner | Shared platform service and operational outcomes | Ownership of all business-domain data |
| Data Consumer | Correct and approved use of a data product; feedback and defect reporting | Ownership of source truth |

## 3. Proposed domain ownership map

| Domain | Primary Data Owner (role) | Stewardship | Important data concepts | Critical controls / consumers |
|---|---|---|---|---|
| Customer and Party | Global Customer Domain Owner | Customer Data Steward(s), regional delegates | Party, person, organization, identifiers, relationship, consent / preference where applicable | Identity resolution, duplicate handling, purpose limitation; Customer 360, onboarding, service |
| Account and Deposit | Head of Deposit / Account Domain | Account Data Steward | Account, account status, currency, balance type, ownership relationship | Balance semantics, effective dating, account status; customer, finance, risk |
| Payments and Transfers | Global Payments Data Owner | Payments Data Steward | Payment instruction, payment leg, status, rail, settlement, corridor, fees | Event ordering, idempotency, settlement state, trace identifiers; fraud, AML, finance |
| Fraud and AML | Financial Crime / AML Data Owner | Financial Crime Data Steward | Alert, scenario, case, disposition, investigation, suspicious activity indicator | Restricted access, label provenance, audit trail, case lifecycle; investigators, compliance, risk |
| Credit and Lending | Credit Risk Data Owner | Credit Data Steward | Application, borrower, facility, exposure, collateral, delinquency, default | Exposure basis, default definition, model lineage, reporting cut-off; credit risk, finance |
| Finance and General Ledger | Group Finance Data Owner / Controller | Finance Data Steward | Journal, account code, ledger balance, currency, FX rate, close period | Reconciliation, accounting calendar, FX source/time, sign-off; finance, regulatory reporting |
| Reference and FX Data | Enterprise Reference Data Owner (delegated by Finance / Data Office) | Reference Data Steward | Currency, country, legal entity, calendar, FX rate, product code | Authoritative source, effective time, versioning; all domains |

## 4. Shared data products

Shared products require a product owner in addition to source-domain owners. The product owner manages the product contract and user outcomes; source Data Owners remain accountable for the meaning and permitted use of contributed domain data.

| Data product | Product Owner | Contributing Data Owners | Key consumers |
|---|---|---|---|
| `dp_customer_360` | Customer 360 Product Owner | Customer, Account, Payments, Credit, Finance, Financial Crime as approved | Relationship managers, service analytics, approved risk users |
| `dp_cross_border_payment_risk` | Financial Crime Analytics Product Owner | Payments, Customer, Account, Reference/FX, Financial Crime | Fraud analysts, AML investigators, approved risk teams |
| `dp_credit_risk_portfolio` | Credit Risk Analytics Product Owner | Customer, Account, Credit, Collateral, Finance, Reference/FX | Credit risk, portfolio management, finance |
| `dp_group_finance_consolidation` | Group Finance Analytics Product Owner | Finance/GL, Account, Payments, Reference/FX, legal entity reference | Group finance, controllers, approved reporting users |
| `dp_enterprise_reference_data` | Reference Data Product Owner | Reference/FX domain and domain delegates | All approved products and domains |
| `dp_platform_observability` | Data Platform Product Owner | Platform engineering and operations | Engineering, operations, governance, product owners |

The names are proposed logical product identifiers, not deployed resources at this stage.

## 5. Data ownership lifecycle

1. **Nominate:** business executive nominates a Data Owner and alternate for each domain and legal entity scope.
2. **Delegate:** record the individual's authority, region, scope, exclusions, and escalation path.
3. **Define:** owner approves domain definitions, critical data elements, quality expectations, permitted uses, and authoritative sources.
4. **Register:** Data Steward registers terms, ownership, classification, lineage, retention metadata, and approved access process in the catalog.
5. **Operate:** steward monitors rules; source owner and product owner remediate issues in their respective systems; platform team maintains technical controls.
6. **Review:** owner reviews quality, access, policy exceptions, product usage, and unresolved issues on a defined cadence.
7. **Change:** material semantic, schema, quality, or permitted-use changes follow change and contract governance.
8. **Retire:** owner approves business retirement and retention/disposition plan; platform operations execute controlled technical decommissioning.

## 6. Critical Data Elements (CDEs)

A Data Owner should identify CDEs based on business impact, risk, regulatory reporting, customer harm, financial materiality, and downstream dependency. Example candidate CDEs include payment identifier, payment amount, source/target currency, value date, payer/payee identifiers, customer legal-entity identifier, account status, exposure amount, default flag, ledger account, reporting entity, and FX rate with effective timestamp.

CDE designation requires documented rationale, owner approval, data lineage, quality dimensions, measurement thresholds, issue escalation, and evidence of remediation. Do not label every field critical; doing so weakens prioritization.

## 7. Ownership and access are distinct

Data ownership does not grant unrestricted access. Access requires a defined purpose, approved user or workload identity, least privilege, regional and legal-entity scope, classification-aware policy, privacy/control review where required, expiry/re-certification, and auditable implementation. A data owner may recommend or approve business need; security and platform custodians implement and monitor technical enforcement.

## 8. Dispute resolution

For conflicting definitions, affected domain owners document the competing definitions, consumers, impact, source authority, and proposed resolution. The Data Governance Council arbitrates enterprise semantics after domain discussion. Legal interpretation, privacy transfer constraints, or regulatory reporting requirements must be referred to the relevant qualified control specialists; the Council cannot waive those requirements.
