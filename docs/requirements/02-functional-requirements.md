# 02 — Functional requirements

Functional requirements describe observable behavior. They do not prescribe a specific tool unless a technology constraint is explicitly justified by an architecture decision record.

## A. Shared platform and ingestion

| ID | Priority | Requirement | Accountable owner | Verification |
|---|---|---|---|---|
| FR-001 | Must | The platform shall ingest synthetic customer, account, payment, loan, ledger, screening and case data from the source adapters defined in the source inventory. | Data Platform Product Owner | Integration test proves each configured source produces a source-count reconciliation. |
| FR-002 | Must | The platform shall support scheduled batch ingestion with a recorded source identifier, extraction window, run ID and source watermark. | Data Engineering Lead | Run metadata and watermark assertions. |
| FR-003 | Should | The platform shall support change-data-capture events for sources that expose a change log or equivalent event feed. | Data Engineering Lead | Insert/update/delete CDC contract test. |
| FR-004 | Must | The platform shall preserve the original ingested payload in the Bronze layer with ingestion metadata and without silently overwriting prior source versions. | Data Platform Product Owner | Replay and immutability test. |
| FR-005 | Must | The platform shall quarantine records that fail configured structural or critical semantic validation and shall retain reason codes. | Data Quality Lead | Invalid-record test and quarantine inspection. |
| FR-006 | Must | The platform shall make pipeline run status, source watermark, row counts and failure reason available to authorized operators. | Operations Lead | Operator acceptance test. |
| FR-007 | Should | The platform shall support idempotent replay of a defined source partition or event range. | Data Engineering Lead | Replay produces no unintended duplicate business records. |

## B. Customer 360 and identity

| ID | Priority | Requirement | Accountable owner | Verification |
|---|---|---|---|---|
| FR-010 | Must | The Customer 360 product shall resolve source customer records to a governed enterprise party identifier while retaining source-system identifiers and match provenance. | Customer Data Owner | Golden-record and lineage tests. |
| FR-011 | Must | The product shall represent match confidence and distinguish deterministic, probabilistic, manual-review and unresolved matches. | Customer Data Owner | Match-outcome test cases. |
| FR-012 | Must | Authorized consumers shall be able to retrieve a customer profile with permitted identity, KYC status, account relationships and profile freshness metadata. | Customer 360 Product Owner | API/query contract test plus authorization test. |
| FR-013 | Must | The product shall represent conflicting or stale source attributes without silently concealing the source and survivorship decision. | Customer Data Steward | Conflict and survivorship test. |

## C. Payments, fraud and AML

| ID | Priority | Requirement | Accountable owner | Verification |
|---|---|---|---|---|
| FR-020 | Must | Payment Intelligence shall represent payment lifecycle state transitions with event time, processing time, source event ID and correlation ID. | Payments Data Owner | Ordered and out-of-order event tests. |
| FR-021 | Must | The platform shall detect duplicate event identifiers and apply the approved deduplication policy without deleting the raw source evidence. | Payments Data Owner | Duplicate/replay test. |
| FR-022 | Must | The Fraud Intelligence product shall calculate versioned risk features and scores from approved synthetic payment and customer signals. | Fraud Product Owner | Reproducible feature and scoring test. |
| FR-023 | Must | Every fraud score or alert exposed to a user shall include model/rule version, scoring timestamp and explanation or reason codes appropriate to the configured method. | Fraud Product Owner | Explainability metadata test. |
| FR-024 | Must | The AML product shall link monitoring alerts to underlying transactions, parties, screening signals and investigation cases using traceable identifiers. | MLRO / AML Product Owner | Case-to-source lineage test. |
| FR-025 | Must | Authorized investigators shall be able to record case status, disposition, rationale, reviewer and timestamps in the simulated workflow. | MLRO / AML Product Owner | Role-based case workflow test. |
| FR-026 | Must | The platform shall not automatically execute a payment, freeze an account, reject a customer or submit a regulatory filing based solely on a portfolio fraud/AML score. | Chief Compliance Officer | Design review and negative integration test. |

## D. Credit risk, finance and reporting

| ID | Priority | Requirement | Accountable owner | Verification |
|---|---|---|---|---|
| FR-030 | Must | Credit Risk Intelligence shall represent borrower, facility, exposure, repayment, arrears, risk grade and effective dates with defined business keys. | Credit Risk Data Owner | Referential-integrity and reconciliation tests. |
| FR-031 | Should | The product shall calculate portfolio measures by approved currency, legal entity, product, region and reporting date. | Credit Risk Product Owner | Aggregation and currency test. |
| FR-032 | Must | Financial Consolidation shall map source ledger accounts to a versioned group chart-of-accounts mapping. | Group Finance Data Owner | Mapping coverage and unmapped-account test. |
| FR-033 | Must | Consolidated amounts shall retain transaction currency, functional currency, reporting currency, FX rate identifier and conversion date. | Group Controller | FX reproducibility test. |
| FR-034 | Must | The platform shall reconcile source ledger totals to curated and reported totals, with explicit tolerances and break classifications. | Group Controller | Reconciliation control test. |
| FR-035 | Must | Regulatory Reporting datasets shall retain source lineage, transformation version, reporting period, adjustments, approval status and reproducible output identifiers. | Regulatory Reporting Owner | Evidence-pack and rerun test. |

## E. Governance, access and consumption

| ID | Priority | Requirement | Accountable owner | Verification |
|---|---|---|---|---|
| FR-040 | Must | Each published data product shall expose a product owner, data owner, steward, description, schema/version, quality status, freshness, lineage and permitted-use classification. | Chief Data Office | Catalog completeness test. |
| FR-041 | Must | The platform shall enforce authorization before a user or service can read restricted datasets or invoke protected product interfaces. | Security Owner | Positive and negative access tests. |
| FR-042 | Must | The platform shall log privileged access, policy changes, sensitive-data access and administrative actions with actor and timestamp. | Security Operations Lead | Audit-event test. |
| FR-043 | Should | Authorized analytical consumers shall query approved Gold datasets without requiring direct access to operational source systems. | Analytics Product Owner | Consumer access test. |
| FR-044 | Must | The platform shall record data product publication, deprecation and retirement states and notify registered consumers of breaking changes. | Data Product Owner | Lifecycle notification test. |

## F. Requirements for portfolio scope

The first executable release will prioritize a thin vertical slice: synthetic payment events → ingestion → Bronze → validated Silver → fraud features/score → Gold serving → quality/lineage/monitoring. Customer, AML, credit, finance and regulatory products will be developed in incrementally testable slices. This sequencing does not remove their documented target requirements; it defines implementation order.
