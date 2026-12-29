# 08 — KPI, Business Goal, Use-Case and Data-Product Traceability

## 1. Traceability principles

Every published KPI must trace to a Stage 01 business goal, a defined use case, an authoritative data product, source systems, an owner and one or more quality controls. Traceability must work in both directions: from strategic goal to technical implementation and from a data field back to the business decision it supports.

## 2. Goal to use-case mapping

| Stage 01 goal | Primary use cases | Example KPIs | Candidate data products |
|---|---|---|---|
| BG-01 Global fraud detection and AML | UC-FR-01, UC-AML-02 | KPI-FR-01 to KPI-FR-07; KPI-AML-01 to KPI-AML-06 | `dp_payment_risk_decisions`, `dp_aml_alerts_and_cases` |
| BG-02 Global Customer 360 | UC-C360-03 | KPI-C360-01 to KPI-C360-07 | `dp_customer_360`, `dp_party_identity_links` |
| BG-03 Global credit risk | UC-CR-04 | KPI-CR-01 to KPI-CR-07 | `dp_credit_risk_exposures`, `dp_credit_early_warnings` |
| BG-04 Financial consolidation | UC-FIN-05 | KPI-FIN-01 to KPI-FIN-07 | `dp_financial_consolidation`, `dp_reconciliation_breaks` |
| BG-05 Data trust and governance | All use cases, UC-DP-06 | KPI-DQ-01 to KPI-DQ-06; KPI-GV-01 to KPI-GV-03 | `dp_data_quality_results`, `dp_data_lineage` |
| BG-06 Reliability and scalability | All use cases, UC-DP-06 | KPI-DP-01 to KPI-DP-06 | `dp_pipeline_operations`, `dp_data_product_health` |
| BG-07 Privacy and regional protection | UC-C360-03 and all data-sharing flows | KPI-GV-04 to KPI-GV-06 | `dp_data_access_audit`, `dp_policy_control_evidence` |
| BG-08 Reuse and FinOps | All use cases | KPI-FO-01 to KPI-FO-05 | `dp_platform_cost_allocation`, shared domain products |

## 3. KPI-to-data-product mapping

| KPI family | Primary data product(s) | Minimum lineage needed |
|---|---|---|
| Fraud precision, recall and loss | `dp_payment_risk_decisions`, `dp_fraud_adjudications`, `dp_payment_settlements` | Payment event → decision/alert → case disposition → recognized loss/recovery |
| AML investigation metrics | `dp_aml_alerts_and_cases`, `dp_case_events` | Alert source/version → case event → disposition/escalation/filing milestone |
| Customer 360 quality | `dp_customer_360`, `dp_party_identity_links` | Source party record → match decision → golden record/attribute survivorship |
| Credit portfolio metrics | `dp_credit_risk_exposures`, `dp_loan_facilities`, `dp_repayment_events` | Facility/account → balance and delinquency logic → portfolio aggregation |
| Financial consolidation | `dp_financial_consolidation`, `dp_reconciliation_breaks`, `dp_fx_rates` | Source journal → mapping/reconciliation → FX conversion → group aggregate |
| Platform reliability and data quality | `dp_pipeline_operations`, `dp_data_quality_results`, `dp_data_product_health` | Source/run/check telemetry → quality/freshness calculation → service scorecard |
| Governance and privacy | `dp_catalog_assets`, `dp_data_access_audit`, `dp_policy_control_evidence` | Asset/field classification → policy/access event → review evidence |
| FinOps | `dp_platform_cost_allocation`, usage telemetry | Resource/workload/environment → allocation rule → unit cost |

These are logical product names. Physical formats, storage engines, table names and topic names will be selected in later architecture and modeling stages.

## 4. Critical source-to-KPI dependencies

| KPI | Required source facts | Critical failure mode |
|---|---|---|
| Fraud precision | Alert identity, adjudication outcome, final disposition timestamp | Treating unresolved alerts as legitimate |
| Fraud recall | Matured fraud case universe, discovery source, detection relation, observation window | Incomplete ground truth or label leakage |
| Fraud loss rate | Confirmed loss, recovery, settlement value, FX policy | Mixing currencies or mixing event and accounting dates |
| Golden-record coverage | Active party population, match decision, survivorship status | False merge inflates apparent coverage |
| NPL ratio | Gross loan balance, non-performing classification and reporting date | Inconsistent jurisdiction/product definitions |
| Reconciliation completion | Expected control groups, source totals, match status, sign-off | Zero net difference hides offsetting unmatched items |
| Data freshness | Source event time, ingestion time, publication time, objective | Using job completion time only |
| Unit processing cost | Workload attribution, resource usage, shared-cost policy, throughput | Unallocated shared infrastructure distorts unit cost |

## 5. Data product ownership proposal

| Product | Business owner | Technical owner | Primary consumers |
|---|---|---|---|
| `dp_payment_risk_decisions` | Fraud Risk Product Owner | Payments Data Product Owner | Fraud operations, payment risk, analytics |
| `dp_aml_alerts_and_cases` | MLRO / AML Operations | AML Data Product Owner | Authorized investigators, Compliance |
| `dp_customer_360` | Customer Data Owner | Customer Data Product Owner | CRM, service, risk (role-filtered) |
| `dp_credit_risk_exposures` | Chief Credit Risk delegate | Credit Data Product Owner | Credit risk, portfolio management, Finance |
| `dp_financial_consolidation` | Group Financial Controller | Finance Data Product Owner | Finance, controllership, authorized reporting |
| `dp_data_product_health` | Platform Product Owner | Data Platform Engineering | Domain owners, SRE, governance |

Names are role-based placeholders for the fictional institution. Named individuals and RACI assignments will be formalized in Stage 03.

## 6. Traceability acceptance rule

A KPI cannot be promoted to an executive dashboard if any of the following is missing: approved formula, population, time window, accountable owner, source of truth, quality controls, lineage, refresh expectation, target approval or access policy.
