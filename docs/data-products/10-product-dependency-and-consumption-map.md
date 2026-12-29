# 10 — Product Dependency and Consumption Map

## 1. Design intent

The seven products form a governed dependency graph. Shared ingestion and canonical reference data reduce repeated source integration, while each product owns its business semantics and consumer-facing interface.

## 2. High-level dependency map

```mermaid
flowchart TD
    CBS[Core Banking System] --> C360[DP-001 Customer 360]
    CRM[CRM and KYC Systems] --> C360
    PAY[Payment Processing Systems] --> PAYINT[DP-002 Payment Intelligence]
    CBS --> PAYINT
    REF[Enterprise Reference and FX Data] --> C360
    REF --> PAYINT
    C360 --> FRAUD[DP-003 Fraud Detection Intelligence]
    PAYINT --> FRAUD
    C360 --> AML[DP-004 AML Investigation Intelligence]
    PAYINT --> AML
    SCREEN[Sanctions and Screening Sources] --> AML
    LOAN[Loan Origination and Servicing] --> CREDIT[DP-005 Credit Risk Intelligence]
    C360 --> CREDIT
    GL[General Ledger and Finance] --> FIN[DP-006 Financial Consolidation]
    PAYINT --> FIN
    CREDIT --> FIN
    FIN --> REG[DP-007 Regulatory Reporting]
    CREDIT --> REG
    PAYINT --> REG
    AML --> REG
    FRAUD --> REG
```

The diagram is conceptual. Actual data sharing must be approved by data owners, privacy/security controls, and the report-specific purpose. DP-007 only consumes AML/Fraud content where an explicit authorized reporting requirement exists.

## 3. Producer-to-consumer matrix

| Producer | Consumer | Shared information | Required control |
|---|---|---|---|
| DP-001 Customer 360 | DP-003 Fraud | Minimized customer/party relationship context | Tokenized keys; purpose-limited attributes |
| DP-001 Customer 360 | DP-004 AML | Approved KYC/customer and party context | Highly restricted access and audit |
| DP-001 Customer 360 | DP-005 Credit | Borrower/related-party identity links | Credit-purpose access; effective dates |
| DP-002 Payment Intelligence | DP-003 Fraud | Canonical payment events and lifecycle | Event identity, freshness, replay safety |
| DP-002 Payment Intelligence | DP-004 AML | Payments, parties, route and timing | Restricted purpose; provenance |
| DP-002 Payment Intelligence | DP-006 Finance | Payment movements and settlement references | Reconciliation and ledger references |
| DP-002 Payment Intelligence | DP-007 Reporting | Approved payment reporting aggregates/elements | Jurisdiction and report-specific mapping |
| DP-005 Credit Risk | DP-006 Finance | Approved exposure and risk-finance measures | Reconciliation and definition alignment |
| DP-005 Credit Risk | DP-007 Reporting | Reportable credit measures | Effective-dated rules and lineage |
| DP-006 Finance | DP-007 Reporting | Approved consolidated financial measures | Frozen, reconciled snapshot |
| DP-003 Fraud | DP-007 Reporting | Only approved fraud-risk measures if required | Aggregation/minimization and explicit approval |
| DP-004 AML | DP-007 Reporting | Only approved AML measures if required | Restricted reporting purpose; no broad case notes |

## 4. End-to-end data flow

1. Source systems emit records, files, API responses, or events.
2. The platform captures raw data with source identity, event time, ingestion time, and batch/offset metadata.
3. Validation checks structural, semantic, referential, security, and contract rules.
4. Domain transformations standardize identifiers, currency, timestamps, status codes, and reference data.
5. Domain product logic creates curated, versioned entities at a declared grain.
6. Product-specific quality, reconciliation, privacy, and lineage controls run before publication.
7. Approved consumers access documented interfaces using least privilege.
8. Observability measures freshness, quality, latency, failures, consumer access, and cost.

The physical Bronze/Silver/Gold implementation and exact pipeline stages are designed in Stages 10–13.

## 5. Dependency failure handling

- A product must expose dependency health and last successful update.
- A downstream product must not silently treat stale or partial upstream data as current and complete.
- Critical consumers must declare whether they can continue with stale data, operate in a degraded mode, or must stop processing.
- Replay and backfill must be idempotent and must preserve original event identity and event time.
- A dependency incident must identify the upstream owner and downstream products affected.
- Cross-domain schema or semantic changes require impact assessment and consumer notification.

## 6. Boundary rule

Do not allow circular product dependencies. If two domains require mutual context, publish a stable shared reference or a separately governed derived product with explicit ownership. Keep the authoritative source for each business fact unambiguous.
