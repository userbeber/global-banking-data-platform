# 4. Goal-to-capability traceability

This document connects strategic goals to business capabilities and later technical evidence. It prevents implementation from becoming a list of unrelated tools.

## 4.1 Traceability matrix

| Goal ID | Business capability | Business use case | Shared data subject areas | Expected analytical or operational outcome | Future evidence |
|---|---|---|---|---|---|
| BG-01 | Payment event monitoring, party context, alert triage and investigation | Cross-border fraud and AML | Payment, customer, account, counterparty, FX/reference, geography, risk indicators | Explainable alerts and investigation-ready evidence | Contract tests, event replay, rule tests, lineage, alert reason codes, freshness and quality reports |
| BG-02 | Customer identity resolution and relationship management | Customer 360 | Customer, party identifier, address/contact, account, relationship, consent/preference where modeled | Governed customer profile with source provenance and match confidence | Identity test fixtures, survivorship tests, duplicate analysis, privacy policy tests |
| BG-03 | Facility and exposure analytics | Credit risk | Customer, account, loan/facility, collateral, repayment, balances, risk attributes, FX/reference | Consistent portfolio and exposure views at a stated as-of date | Reconciliation tests, temporal tests, currency tests, feature lineage and data-quality results |
| BG-04 | Ledger reconciliation and financial consolidation | Finance consolidation | Legal entity, ledger account, journal, subledger, currency, exchange rate, accounting calendar | Reproducible consolidated financial datasets and reconciliation exceptions | Accounting-balance tests, FX provenance, period-close snapshot and reconciliation report |
| BG-05 | Data product trust, quality and metadata management | All use cases | All critical domain entities and datasets | Discoverable definitions, contracts, quality status, lineage and allowed use | Catalog export, contract registry, quality result, lineage graph and issue log |
| BG-06 | Data platform operations and resilience | All use cases | Pipeline runs, events, storage, compute and operational metadata | Reliable processing and recoverable outputs | Pipeline SLO report, monitoring, backup/restore test, incident record and load-test results |
| BG-07 | Identity/access governance, privacy and regional controls | All use cases | Customer, account, payment, credit, investigation and other classified data | Permitted access and controlled data movement | IAM/policy tests, masked-data tests, audit logs, retention evidence and regional-routing tests |
| BG-08 | Shared platform engineering and FinOps | All use cases | Common ingestion, reference data, data contracts and compute resources | Less duplicated engineering and measurable workload cost | Reusable templates, tagging, resource profile, workload cost model and optimization ADRs |

## 4.2 Dependency map

```text
                         BG-05 Data trust and governance
                                      |
BG-07 Privacy and regional controls -+---- Shared governed foundation ---- BG-06 Reliability
                                      |                     |
                                      |                     +-- BG-01 Fraud / AML (flagship)
                                      |                     +-- BG-02 Customer 360
                                      |                     +-- BG-03 Credit risk
                                      |                     +-- BG-04 Finance consolidation
                                      |
                                      +---- BG-08 Reuse and FinOps
```

BG-05, BG-06 and BG-07 are cross-cutting foundations. They must be considered in every use case. BG-08 shapes engineering choices and operating practices across the platform.

## 4.3 End-to-end value chains

### Fraud and AML value chain

```text
Payment created or updated
  -> payment event captured
  -> schema and contract validation
  -> customer/account/counterparty context joined
  -> behavioral and reference indicators calculated
  -> explainable rule or model signal generated
  -> alert prioritized for authorized review
  -> investigation evidence assembled
  -> disposition and feedback recorded
  -> monitoring quality and outcomes reviewed
```

### Customer 360 value chain

```text
Customer records from approved systems
  -> identifiers standardized
  -> candidate identities matched
  -> confidence and survivorship rules applied
  -> unresolved conflicts retained for review
  -> governed profile and relationships published
  -> consumers access only permitted attributes
```

### Credit risk value chain

```text
Borrower + facility + collateral + repayment data
  -> source and temporal validation
  -> balances and exposures conformed
  -> currency and as-of rules applied
  -> portfolio measures and features produced
  -> governed risk analytics served
```

### Finance consolidation value chain

```text
Ledger + subledger + accounting calendar + FX reference
  -> source reconciliation
  -> accounting-period and entity validation
  -> approved FX policy applied
  -> consolidated views generated
  -> exceptions and lineage retained
  -> reporting dataset published
```

## 4.4 Cross-cutting non-functional business expectations

The following expectations are business-level statements. Detailed measurable service levels and numeric targets belong in Stage 7.

- **Timeliness:** Time-sensitive payment monitoring must receive relevant event data within a defined business tolerance.
- **Completeness:** Missing critical fields must be visible and handled according to explicit rules, not silently defaulted.
- **Accuracy and reconciliation:** Financial and risk outputs must reconcile to identified sources and documented rules.
- **Traceability:** Consumers must be able to find the source, transformation and version behind a reported value or alert.
- **Security:** Access must be limited to approved roles, purposes and regions.
- **Resilience:** Processing must recover from expected failures without silently losing or duplicating business events.
- **Explainability:** Material alerts and measures must expose contributing facts, rules and data limitations.
- **Cost awareness:** Resource use must be observable and proportionate to the workload and educational objective.

## 4.5 Traceability rule for implementation pull requests

Every significant implementation change should reference at least one goal ID (BG-01 through BG-08), a requirement ID once Stage 6 exists, or an operational/control objective. A pull request that introduces a new service or dataset without a business or control traceability link should explain why it is necessary or be reconsidered.
