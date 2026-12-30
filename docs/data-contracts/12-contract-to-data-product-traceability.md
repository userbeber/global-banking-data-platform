# 12 — Contract-to-data-product traceability

| Contract | Producers | Consumers / products | Key control |
|---|---|---|---|
| Payment lifecycle event v1/v2 | Payment simulator / payment processing domain | Payment Intelligence, Fraud Detection, AML, Finance | Event identity, time, amount unit and currency |
| Customer reference | CRM / core banking domain | Customer 360, Credit Risk, AML | Pseudonymous identifier and controlled identity resolution |
| Fraud alert (future contract) | Fraud domain | Fraud Investigation, AML, Regulatory Reporting | Risk reason, model/rule version and decision provenance |
| Ledger journal (future contract) | General Ledger | Financial Consolidation, Regulatory Reporting | Balanced entries, accounting period and currency |

The payment event is the executable contract in this stage. Other rows are planned contract candidates and must not be represented as implemented schemas until their schema files and tests exist.
