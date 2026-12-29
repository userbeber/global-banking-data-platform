# 04 — Data Architecture

## 1. Logical zones

| Zone | Purpose | Typical content | Mutability policy |
|---|---|---|---|
| Landing | Receive files/events and preserve transport evidence | Original payload, receipt metadata, checksum | Immutable per arrival; replays create new arrivals. |
| Bronze | Source-aligned history | Raw/decoded source records, source keys, event metadata | Append-only or controlled versioned writes. |
| Silver | Conformed, validated enterprise data | Standardized timestamps, currency, entities, deduplicated events | Rebuildable with versioned logic. |
| Gold | Certified domain data products | Customer, payment, fraud, AML, credit, finance and reporting products | Product contract and release controlled. |
| Feature/ML | Point-in-time features and model datasets | Feature values, labels, snapshots, lineage | Versioned and reproducible. |
| Restricted | Highly sensitive records and joins | Direct identifiers, AML case details, sensitive attributes | Tightly controlled and region-aware. |

## 2. Data domain boundaries

- Customer and Party.
- Account and Deposit.
- Payment and Settlement.
- Fraud and Financial Crime.
- AML Case and Investigation.
- Loan and Credit Risk.
- General Ledger and Finance.
- Reference and FX.
- Regulatory Reporting.
- Platform Operations and Data Quality.

Each domain defines data owner, steward, canonical terms, identifiers, product contracts and quality rules.

## 3. Key modeling principles

- Preserve source business keys and generate stable platform surrogate keys where required.
- Represent valid time and system/transaction time when historical corrections matter.
- Store timestamps in UTC while preserving source timezone and original business date.
- Store monetary value as fixed-precision decimal, never floating point; carry ISO currency code and scale.
- Distinguish transaction amount, settlement amount, fee, ledger amount and converted reporting amount.
- Use explicit FX rate type, rate timestamp, source and conversion direction.
- Model payment lifecycle as events plus a derived current state; retain event history.
- Handle customer identity links as governed, explainable relationships with confidence/provenance.
- Preserve deletion, correction and retention evidence according to approved policy.

## 4. Lakehouse table format

AWS target: S3 object storage with Parquet and Apache Iceberg tables, registered in AWS Glue Data Catalog. Table properties, partitioning, compaction, snapshot expiry and schema evolution require workload-specific policies.

Local profile: S3-compatible storage and Parquet datasets first; add Iceberg where the selected local query/compute engine supports the required feature set. Test table format compatibility rather than assuming perfect parity.

## 5. Partitioning and performance

Partition by stable, frequently filtered dimensions such as event date and, where justified, region. Avoid high-cardinality partitions such as customer ID or payment ID. Use sort/order strategies and file compaction to reduce small-file overhead. Partition choices must be supported by query patterns and representative benchmarks.

## 6. Data lifecycle

Every dataset needs classification, owner, purpose, retention period, legal hold behavior, deletion/erasure handling, archival tier and disposal evidence. Retention is a policy decision per jurisdiction and record type; there is no single global default period.

## 7. Reconciliation controls

For financial data, compare counts, debit/credit totals, currency totals, source control totals and business-date completeness across source, Bronze, Silver and Gold. Use explicit exception categories and approved tolerances. Never silently drop out-of-balance records to make a pipeline pass.

## 8. Data quality dimensions

Completeness, validity, uniqueness, consistency, timeliness, accuracy where independently verifiable, referential integrity, reconciliation and freshness. Each critical rule has severity, threshold, owner, quarantine behavior, remediation SLA and evidence.
