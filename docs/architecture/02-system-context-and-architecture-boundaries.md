# 02 — System Context and Architecture Boundaries

## 1. System context

The enterprise data platform is an analytical and data-product platform. It is not the system of record for customer accounts, payment execution, loan servicing or the general ledger. Operational source systems remain authoritative for their defined business records.

## 2. External actors and systems

| Actor/system | Interaction with platform | Trust assumption |
|---|---|---|
| Core Banking | Customer, account, balance and product changes | Source remains system of record; read-only extraction by approved interface. |
| Payment Processing | Payment lifecycle events and settlement status | Events may be duplicated, delayed or reordered. |
| CRM | Customer relationship and interaction data | Identifiers require identity-resolution rules. |
| Fraud Platform | Signals, scores, alerts and confirmed outcomes | Model scores are not proof of fraud. |
| AML Platform | Monitoring events, matches and case dispositions | Access is restricted and purpose-bound. |
| Lending Platform | Applications, facilities, repayment and arrears | Credit semantics and snapshot dates must be explicit. |
| General Ledger | Journal, account and close data | Financial reconciliation is mandatory. |
| FX Provider | Reference rates and rate metadata | Capture provider, rate type, timestamp, base/quote and publication status. |
| BI and ML consumers | Query governed products and features | Access must be authorized for purpose and region. |
| Regulators/auditors | Approved evidence and reports | Export is controlled, reproducible and logged. |

## 3. Context diagram

```mermaid
flowchart LR
  subgraph Sources[Operational and External Sources]
    CBS[Core Banking]
    PAY[Payments]
    CRM[CRM]
    FRD[Fraud]
    AML[AML]
    LND[Lending]
    GL[General Ledger]
    FX[FX Provider]
    REF[Reference Data]
  end
  subgraph Platform[Enterprise Data Platform]
    ING[Ingestion and Event Backbone]
    LAKE[Governed Lakehouse]
    CAT[Catalog, Contracts and Lineage]
    ORCH[Orchestration and Transformation]
    SERV[Data Product Serving]
  end
  subgraph Consumers[Approved Consumers]
    BI[BI and Regulatory Analytics]
    ML[Fraud, AML and Credit ML]
    API[Internal Data APIs]
    AUD[Audit and Control Evidence]
  end
  Sources --> ING --> LAKE
  CAT --- LAKE
  ORCH --> LAKE
  LAKE --> SERV
  SERV --> BI
  SERV --> ML
  SERV --> API
  SERV --> AUD
```

## 4. In scope

- Source onboarding and data ingestion.
- Raw, standardized and curated data layers.
- Metadata, catalog, lineage, contracts and data quality.
- Batch and streaming processing.
- Data product serving for approved analytics and ML use.
- Identity, secrets, network, encryption and audit controls.
- CI/CD, infrastructure as code, observability and recovery.

## 5. Out of scope

- Executing or authorizing payments.
- Changing balances or writing back to the core ledger.
- Replacing operational CRM, AML case management or loan-origination systems.
- Making autonomous regulatory filing decisions.
- Treating model predictions as final customer or legal determinations.
- Hosting real personal or payment-card data in the public portfolio.

## 6. System-of-record boundaries

Each source assessment in Stage 8 must nominate an authoritative source for each business entity and attribute. Conflicting records are handled through survivorship, reconciliation or stewardship workflows; the data platform must not silently overwrite authoritative source facts.

## 7. Interface boundary rules

- Inbound: approved APIs, CDC, event topics, secure file transfer or controlled batch extracts.
- Outbound: governed tables/files, internal APIs, feature datasets and approved reports.
- No shared database credentials between source systems and analytics consumers.
- No direct public access to storage endpoints or broker administration interfaces.
- Cross-region movement requires a documented lawful purpose and data-residency approval.
