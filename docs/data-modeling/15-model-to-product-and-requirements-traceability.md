# 15 — Model-to-Product and Requirements Traceability

| Model area | Source domains | Product consumers | Requirement/KPI examples |
|---|---|---|---|
| Party and Customer | Core Banking, CRM, KYC | Customer 360, Fraud, AML, Credit | Identity uniqueness, customer completeness, profile freshness |
| Account and Relationship | Core Banking | Customer 360, Payment, Finance | Valid ownership dates, account status, currency consistency |
| Payment and Payment Event | Payments | Payment Intelligence, Fraud, AML | Idempotency, lifecycle completeness, event latency |
| Fraud Alert | Fraud Platform, Payments | Fraud Detection, AML | Alert provenance, risk score validity, disposition capture |
| AML Case | AML Platform, Payments, Customer | AML Investigation, Regulatory Reporting | Case access controls, evidence lineage, auditability |
| Loan Facility | Lending | Credit Risk | Exposure completeness, effective dates, currency consistency |
| Ledger Journal and Line | General Ledger | Financial Consolidation, Regulatory Reporting | Journal balancing and close cut-off controls |
| FX Rate | Approved FX provider | Finance, Payments, Credit, Regulatory | Provider provenance, rate type and effective time |

## Traceability rule

Every Gold product field and metric must trace to a Silver entity/attribute or approved derivation, to one or more source fields, to a data contract and to a business requirement or product use case.
