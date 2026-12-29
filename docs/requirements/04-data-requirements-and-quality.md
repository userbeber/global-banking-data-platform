# 04 — Data requirements and quality

## 1. Data principles

Data is managed as a governed product. Each dataset must have defined meaning, business owner, source, grain, keys, temporal behavior, classification, quality rules, lineage, retention and permitted consumers.

## 2. Core data requirements

| ID | Priority | Requirement | Verification |
|---|---|---|---|
| DR-001 | Must | Every canonical entity shall have a documented business definition, grain, primary business key and source-system key strategy. | Model review and schema contract. |
| DR-002 | Must | Identifiers from source systems shall be retained with source namespace and shall not be assumed globally unique unless proven. | Multi-source collision test. |
| DR-003 | Must | Event datasets shall distinguish event time, ingestion time and processing time and define timezone handling. | Late/out-of-order event tests. |
| DR-004 | Must | Effective-dated entities shall define valid-time and, where required, system/recorded-time semantics. | Historical state reconstruction test. |
| DR-005 | Must | Monetary values shall carry amount, ISO currency code, scale/precision policy and applicable FX conversion metadata. | Currency and precision tests. |
| DR-006 | Must | Sensitive attributes shall be classified and minimized; synthetic identifiers shall be used in the portfolio. | Data inventory and scan. |
| DR-007 | Must | Every curated and served dataset shall expose source lineage, transformation version and processing/run identifier. | Lineage completeness test. |
| DR-008 | Must | Schema changes shall be versioned and checked for compatibility before production of a new contract version. | Compatibility test suite. |
| DR-009 | Must | Critical records and financial aggregates shall be reconciled from source through Bronze, Silver and Gold with count/amount controls where applicable. | Reconciliation test and exception report. |
| DR-010 | Must | Data retention and deletion behavior shall be policy-driven by data class and jurisdiction; a generic retention period shall not override legal hold. | Policy review and lifecycle test. |

## 3. Data quality dimensions and controls

| Dimension | Example banking rule | Severity / handling |
|---|---|---|
| Completeness | Every posted payment has payment ID, status, amount, currency and event time. | Critical failure: quarantine or block publication. |
| Uniqueness | A source event ID is unique within its source namespace. | Duplicate: deduplicate by policy and preserve raw evidence. |
| Validity | Currency is in the supported reference set; status is in the approved domain. | Invalid: quarantine with reason code. |
| Consistency | Payment amount/currency agree across lifecycle events subject to documented adjustments. | Mismatch: create exception and alert. |
| Referential integrity | Every payment references a known or explicitly unresolved account/customer key. | Unresolved relationship: flag; do not invent a link. |
| Timeliness | Product freshness is within its approved service objective. | Stale product: publish status and alert consumer. |
| Accuracy / reconciliation | Ledger and consolidated balances reconcile within owner-approved tolerance. | Break: block report certification until resolved or approved. |
| Integrity | Hash/checksum or immutable object metadata detects unintended raw-file alteration where supported. | Integrity failure: stop processing and investigate. |

## 4. Bronze / Silver / Gold requirements

- **Bronze:** preserve source payload and ingestion metadata; append/replay safely; restrict raw-data access; record source and run identity.
- **Silver:** standardize types, timestamps, identifiers, reference data and quality status; retain rejected/quarantined records and reason codes; do not erase source provenance.
- **Gold:** expose domain-owned product semantics and approved aggregates; enforce product contracts, quality gates and consumer authorization; publish freshness and lineage metadata.

A record must not be silently dropped. Every rejected, deduplicated, corrected or excluded record must have an observable disposition and an auditable reason appropriate to the use case.

## 5. Data product contract minimum

Each product contract must include: product ID and owner; purpose and permitted use; schema and version; field names/types/nullability/definitions; grain and keys; event-time semantics; classification; quality rules and thresholds; freshness objective; lineage; retention/deletion policy reference; compatibility policy; contact/escalation route; example payloads using synthetic data.

## 6. Banking-specific semantic controls

- Customer identity resolution stores match method, confidence, survivorship rule and provenance.
- Payments distinguish initiated, accepted, pending, settled, rejected, returned and reversed states where relevant; transitions must be defined by the synthetic source contract.
- Fraud and AML outcomes distinguish alert, investigation, disposition and confirmed outcome; an alert is not proof of crime or fraud.
- Credit measures define exposure date, default/arrears semantics, collateral treatment and currency basis.
- Finance measures preserve legal entity, ledger period, account mapping version, FX rate source/date and adjustment status.
- Regulatory outputs retain reporting rule/version, reporting period, source lineage, control totals and approval evidence.

## 7. Quality gates

A product cannot be marked `Published` if a critical contract, access, provenance or reconciliation gate is failing. Non-critical exceptions require owner, severity, expiry date, compensating control and consumer notification. Quality scores must not obscure critical failures through averaging.
