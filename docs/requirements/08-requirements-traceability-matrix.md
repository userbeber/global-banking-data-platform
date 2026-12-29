# 08 — Requirements traceability matrix

This matrix connects the goals and use cases from Stages 1–2, ownership from Stage 3, data products from Stage 4 and value cases from Stage 5 to requirement groups and verification. It is a controlled summary; the full requirement statement remains in its source document.

## 1. Goal and product traceability

| Goal | Business use case | Primary data products | Requirement groups | Verification evidence |
|---|---|---|---|---|
| BG-01 Fraud detection and AML | Cross-border transaction monitoring and investigation | DP-002, DP-003, DP-004, DP-001 | FR-020–026, DR-003/007, IR-004/007, SEC-013 | Event replay tests, feature/score tests, case lineage and negative-action tests. |
| BG-02 Customer 360 | Unified customer profile and identity resolution | DP-001 | FR-010–013, DR-001/002/004/006, SEC-007/008 | Match-provenance, survivorship, privacy and access tests. |
| BG-03 Credit risk | Portfolio exposure and credit monitoring | DP-001, DP-005 | FR-030/031, DR-005/009, SEC-002 | Exposure aggregation, effective-date, reconciliation and access tests. |
| BG-04 Financial consolidation | Multi-entity and multi-currency reporting | DP-006, DP-007 | FR-032–035, DR-005/009, SEC-006 | Ledger mapping, FX reproducibility and reconciliation tests. |
| BG-05 Data trust and governance | Consistent enterprise data products | All products | FR-040/044, DR-007/008, IR-008 | Catalog, contract, lineage and compatibility tests. |
| BG-06 Reliability and scalability | Dependable processing and serving | Shared platform / all products | NFR-001–034, OPS-001–012 | Load, fault-injection, recovery, deployment and monitoring evidence. |
| BG-07 Privacy and regional protection | Controlled processing by purpose and jurisdiction | All products | SEC-001–014, DR-006/010 | Access tests, inventory, policy metadata and retention tests. |
| BG-08 Reuse and FinOps | Shared products with transparent cost | All products | NFR-020–034, OPS-011, FR-043 | Reuse/consumer evidence, benchmark and cost reports. |

## 2. Stakeholder accountability traceability

| Requirement domain | Accountable stakeholder role | Consulted roles |
|---|---|---|
| Customer identity and profile | Customer Data Owner / Customer 360 Product Owner | Data Steward, Privacy Officer, Fraud and Credit consumers |
| Payments | Payments Data Owner / Payment Product Owner | Operations, Fraud, AML, Finance |
| Fraud signals and outcomes | Fraud Product Owner | Fraud Operations, Model Risk, Security, Data Engineering |
| AML cases | MLRO / AML Product Owner | Compliance, Investigations, Privacy, Legal |
| Credit exposure | Credit Risk Data Owner | CRO delegate, Finance, Model Risk |
| Ledger and consolidation | Group Finance Data Owner / Controller | Finance Operations, Regulatory Reporting |
| Regulatory reporting | Regulatory Reporting Owner | Compliance, Finance, Risk, Internal Audit |
| Shared platform | Data Platform Product Owner | CDO, CIO, Security, Operations, all product owners |

## 3. Verification mapping by requirement family

| Family | Required verification types | Evidence artifact |
|---|---|---|
| FR | Unit, integration, API and end-to-end tests; workflow review | Test report and sample synthetic output. |
| NFR | Load, latency, resilience, usability and maintainability tests | Benchmark report with hardware/workload details. |
| DR | Schema, quality, reconciliation, lineage and retention tests | Quality results, lineage graph and reconciliation report. |
| IR | Contract, compatibility, retry, replay and failure tests | Contract-test report and sample event/API fixtures. |
| SEC | Threat/control review, access tests, secret/dependency scan | Scan artifact, role matrix and control-review record. |
| OPS | Deployment, monitoring, alert, backup and restore exercises | Runbook execution evidence and recovery report. |

## 4. Traceability completeness rules

A requirement cannot be approved unless it links to at least one source need or control. A Must requirement must have a named owner and verification method. Every published data product must map to its requirements and tests. A KPI must map to an approved definition, source data and accountable owner. Any orphan requirement, product or test must be resolved or recorded as an approved exception.

## 5. Implementation backlog sequencing

The first end-to-end vertical slice is the payment/fraud path: synthetic payment source → event/batch ingestion → Bronze → Silver standardization and quality → fraud feature/score → Gold product → access control, lineage, monitoring and test evidence. Shared contract, identity, security and operational requirements are implemented before or with the slice. Remaining products follow incrementally while preserving the same product contract and governance standards.
