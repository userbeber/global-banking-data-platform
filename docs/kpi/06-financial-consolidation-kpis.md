# 06 — Financial Consolidation and Regulatory Reporting KPI Catalog

## 1. Objective

Measure the completeness, accuracy, traceability and timeliness of multi-entity financial data consolidation. The General Ledger remains the authoritative accounting record; the data platform provides controlled integration, reconciliation and analytical serving.

## 2. KPI catalog

| ID | KPI | Formula | Initial pilot objective / control | Owner | Cadence |
|---|---|---|---|---|---|
| KPI-FIN-01 | Reconciliation completion by deadline | Reconciliation groups fully reconciled and signed off by deadline ÷ groups due | ≥ 99% in pilot close calendar | Group Financial Controller | Daily during close |
| KPI-FIN-02 | Unreconciled value | Sum of absolute unmatched amounts in the reporting currency under the approved reconciliation method | Establish baseline; zero unexplained material breaks at sign-off | Reconciliation Owner | Daily |
| KPI-FIN-03 | Aged-break rate | Open breaks older than approved ageing threshold ÷ all open breaks | Declining trend; threshold is Finance-owned | Finance Operations | Daily / weekly |
| KPI-FIN-04 | FX conversion coverage | Eligible financial records with approved FX rate and traceable conversion ÷ records requiring conversion | 100% before publication | Finance Data Owner | Each reporting run |
| KPI-FIN-05 | Consolidation data completeness | Expected entity/ledger/currency-period combinations received and validated ÷ combinations expected | 100% for mandatory reporting scope before close sign-off | Consolidation Owner | Each close cycle |
| KPI-FIN-06 | Close reporting timeliness | Required reports published and approved by agreed close deadline ÷ reports due | ≥ 99% in pilot; deadline set by Finance calendar | Group Controller | Monthly |
| KPI-FIN-07 | Journal lineage coverage | Published journal/ledger aggregates traceable to source journal identifiers and transformation versions ÷ in-scope aggregates | 100% for critical reported aggregates | Finance Data Product Owner | Each reporting run |

## 3. Financial calculation controls

- Preserve source ledger, account, legal entity, accounting period, posting date, effective date, debit/credit indicator, transaction currency and functional currency.
- Reconciliation must define matching keys, tolerances, timing differences, reversals, duplicate postings, suspense accounts and approved manual adjustments.
- Use signed amounts consistently. State whether a displayed break is net, gross, absolute or direction-specific.
- Do not mark a reconciliation complete merely because the net difference is zero; offsetting unmatched amounts can conceal errors.
- FX conversion must store source amount, source currency, target currency, rate, rate type, rate source, effective timestamp, conversion timestamp and rounding rule.
- Distinguish transaction-date, average-period, closing and historical rates. Finance owns which rate applies to each report.
- Consolidation must explicitly handle intercompany eliminations, ownership, minority interests, entity hierarchy and reporting calendar where applicable.
- A regulatory report must be governed by its own approved data definition, lineage, control owner, jurisdiction, reporting calendar and sign-off. A dashboard is not by itself a regulatory submission.

## 4. Key dimensions

Legal entity, jurisdiction, ledger, account, accounting period, source system, posting currency, functional currency, group reporting currency, FX rate type, reconciliation status, break ageing and report version.

## 5. Business decisions

Prioritize source-system remediation, close staffing, reconciliation automation, FX control remediation, report release readiness and financial audit evidence.
