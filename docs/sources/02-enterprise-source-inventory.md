# 02 — Enterprise Source-System Inventory

All system names and technical characteristics below are fictional assumptions for the portfolio scenario. They define what the synthetic source simulators will represent; they are not claims about a real bank's estate.

| ID | Fictional source | Primary responsibility | Main data | Proposed extraction pattern | Criticality |
|---|---|---|---|---|---|
| SRC-01 | Global Core Banking (GCB) | Accounts, balances, customer-account links, postings | Customer, account, ledger posting, balance snapshot | CDC from read replica or transactional outbox; periodic snapshot reconciliation | Tier 1 |
| SRC-02 | Global Payments Hub (GPH) | Domestic and cross-border payment lifecycle | Payment instruction, status event, settlement, fee | Event stream plus API/batch reconciliation | Tier 1 |
| SRC-03 | Customer Relationship Platform (CRP) | Customer profile, contact preferences, relationship interactions | Party, address, contact point, consent, relationship | API and incremental batch; CDC if approved | Tier 2 |
| SRC-04 | Fraud Decision Engine (FDE) | Fraud decisions, scores, alerts and investigator feedback | Score, rule hit, alert, disposition | Event stream and controlled case export | Tier 1 |
| SRC-05 | Financial Crime Monitor (FCM) | AML monitoring, screening and case workflow | Monitoring alert, match, case, investigation outcome | Restricted event/API feed with strict purpose controls | Tier 1 |
| SRC-06 | Lending and Credit Platform (LCP) | Applications, facilities, repayment, arrears and credit decisions | Application, facility, repayment, risk grade | CDC/API plus periodic snapshot | Tier 2 |
| SRC-07 | Group Finance Ledger (GFL) | Legal-entity books, journals and close controls | Journal, account balance, adjustment, reconciliation | Batch extract with control totals; CDC only if approved | Tier 1 for close windows |
| SRC-08 | Approved FX Reference Provider (FXP) | Reference exchange rates and rate metadata | Currency pair, rate, fixing time, source, quality flag | Authenticated API with immutable response capture | Tier 2 |
| SRC-09 | Enterprise Reference Registry (ERR) | Countries, currencies, legal entities, calendars and regulatory codes | Reference code, hierarchy, effective dates | Versioned file/API and steward-approved releases | Tier 2 |

## Required inventory fields

Every source registry record must include source ID, business purpose, legal entity/country, business owner, technical owner, steward, environment, classification, interface, extraction identity, network path, expected volume, frequency, schema location, key strategy, CDC/change behaviour, retention, service window, recovery dependency, known limitations, evidence link and onboarding status.

## Priority for the local implementation

1. Implement synthetic Core Banking, Payments, CRM and Reference Registry sources first.
2. Add Fraud and AML source simulators using fabricated events and cases.
3. Add Lending and Finance source simulators.
4. Add a deterministic mock FX API.

The sequence supports a coherent flagship payment-fraud/AML flow while limiting local memory and CPU use.
