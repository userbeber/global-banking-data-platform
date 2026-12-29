# 07 — Stakeholder-to-Data-Product Traceability

## 1. Purpose

Trace each Stage 1 business goal and Stage 2 use case to accountable stakeholders, source-domain owners, product owners, consumers, and control functions. The mapping is a proposed baseline. Named delegates, final legal-entity scope, and final product contracts are mobilization tasks.

## 2. Business goal to accountable stakeholder mapping

| Stage 1 goal | Executive sponsor / accountable business role | Data accountability | Key control stakeholders |
|---|---|---|---|
| BG-01 Global fraud detection and AML | Chief Compliance Officer / MLRO with Fraud Operations leadership for fraud outcomes | Financial Crime Data Owner; Payments and Customer Data Owners; Financial Crime Product Owner | Compliance, Risk, Privacy, Security, MRM where models are used |
| BG-02 Global Customer 360 | Retail/Corporate Banking business executive | Customer Data Owner; Customer 360 Product Owner | Privacy, Compliance, Security, regional legal entities |
| BG-03 Global credit risk management | CRO / Credit Risk executive | Credit Data Owner; Credit Risk Product Owner | Risk, Finance, MRM, Privacy, Security |
| BG-04 Global financial consolidation | Group CFO / Finance Controller | Finance Data Owner; Finance Consolidation Product Owner | Finance control, Risk, Compliance, Security, regional entity controllers |
| BG-05 Enterprise data trust and governance | CDO | Domain Data Owners; Data Stewards; Data Governance Council | Risk, Compliance, Privacy, Security, Internal Audit (independent assurance) |
| BG-06 Platform reliability and scalability | CIO / Data Platform Executive | Data Platform Owner; service owners | Security, Operations, business product owners, continuity management |
| BG-07 Privacy and regional data protection | Relevant legal-entity executive under the bank's accountability model | Domain Data Owners and Product Owners for data-use accountability | Regional Privacy Officers, Legal, Compliance, Security |
| BG-08 Data reuse and FinOps | CDO/CIO with Finance sponsorship | Data Product Owners and Data Platform Owner | Finance, Procurement, Security, domain owners |

## 3. Data product accountability mapping

| Logical product | Main Stage 2 use case | Product Owner | Contributing domain Data Owners | Primary consumers | Mandatory consultation / control gates |
|---|---|---|---|---|---|
| `dp_cross_border_payment_risk` | Cross-border fraud detection and AML | Financial Crime Analytics Product Owner | Payments, Customer, Account, Reference/FX, Financial Crime | Fraud analysts, AML investigators, approved risk/compliance teams | MLRO/Compliance, Privacy, Security, Risk, MRM for model-based decisions |
| `dp_customer_360` | Global Customer 360 | Customer 360 Product Owner | Customer, Account, Payments, Credit, Finance; Financial Crime attributes only where approved | Relationship managers, service analytics, approved risk users | Privacy, Legal, Compliance, Security, regional data owners |
| `dp_credit_risk_portfolio` | Global credit risk management | Credit Risk Analytics Product Owner | Credit, Customer, Account, Collateral, Finance, Reference/FX | Credit risk, portfolio management, finance | CRO/Risk, MRM for models, Privacy, Security |
| `dp_group_finance_consolidation` | Global financial consolidation | Finance Analytics Product Owner | Finance/GL, Account, Payments, Reference/FX, legal-entity reference | Group Finance, controllers, approved reporting users | Group Finance Controller, Risk, Compliance, Legal-entity controllers, Security |
| `dp_enterprise_reference_data` | Shared platform capability | Reference Data Product Owner | Reference/FX and domain delegates | All approved data products | CDO, Finance, domain owners, regional control functions where relevant |
| `dp_platform_observability` | Shared platform capability | Data Platform Product Owner | Platform engineering and operations | Engineering, operations, product owners, governance | CISO/Security, service owners, Privacy if logs contain personal data |

## 4. Ownership chain for a representative payment-risk data product

| Lifecycle activity | Accountable role | Responsible role(s) | Evidence |
|---|---|---|---|
| Define business decision and intended outcome | Financial Crime Business Owner | Product Owner, Fraud/AML operations | Product charter and approved use case |
| Define payment and customer semantics | Payments / Customer Data Owners | Domain Stewards | Glossary and CDE register |
| Approve data use and restrictions | Relevant Data Owner under delegated authority | Product Owner prepares purpose and flow | Purpose statement and access decision |
| Assess privacy and regional processing | Regional Privacy/Legal authority under policy | Privacy specialist and architecture team | Assessment and approved transfer/processing conditions |
| Define product contract | Data Product Owner | Data Engineer, Steward, contributing source owners | Versioned schema and contract tests |
| Implement ingestion and transformation | Data Platform / Engineering Owner | Data Engineers, source owners | Code, tests, lineage, deployment record |
| Approve alert definitions and dispositions | MLRO / Financial Crime authority | Fraud Operations, AML investigators, Data Owner | Scenario specification and disposition glossary |
| Validate material model | Model Risk Management | Independent validators | Validation report and approval conditions |
| Monitor product quality and service | Data Product Owner | Steward, engineering, operations | Quality and SLO dashboards; incident records |
| Review business effectiveness | Financial Crime Business Owner | Product Owner, operations, analytics | KPI review and benefits record |

## 5. Traceability requirements for implementation

Every production data product must have a machine-readable or catalog-recorded ownership profile including: unique product ID; business description; product owner; contributing domain owners; technical service owner; steward; consumers; data classification; legal-entity and regional scope; permitted purpose; source systems; contract version; critical data elements; quality rules; service objectives; lineage; retention; access procedure; escalation contact; and review date.

This information will later become metadata in the platform catalog and code-controlled product manifests. Stage 3 documents the target governance model; implementation will be added in later development stages.
