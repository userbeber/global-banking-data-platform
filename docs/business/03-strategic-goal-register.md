# 3. Strategic business goal register

This register is the authoritative list of Stage 1 business goals. IDs are stable references for later requirements, architecture decisions, data products, controls, tests and interview explanations.

| Goal ID | Strategic goal | Business problem addressed | Intended outcome | Initial priority | Primary use case |
|---|---|---|---|---|---|
| BG-01 | Improve identification and investigation of suspicious cross-border payment activity. | Payment events and customer/counterparty context may be fragmented, delayed or difficult to correlate. | Timely, explainable, traceable monitoring and investigation evidence. | P0 | Fraud detection and AML |
| BG-02 | Establish a trusted, privacy-aware global customer view. | Customer records and identifiers may vary across source systems and regions. | Governed customer identity, profile and relationship information with provenance. | P1 | Customer 360 |
| BG-03 | Improve consistency and visibility of credit exposure and portfolio risk. | Lending, repayment and customer data may use different definitions, time cutoffs and currencies. | Comparable, reproducible analytical views of facilities, balances, repayment and risk factors. | P1 | Credit risk |
| BG-04 | Improve transparency and reproducibility of global financial consolidation. | Ledger, subledger and FX reference information may require repeated reconciliation. | Traceable multi-entity, multi-currency reporting datasets and reconciliation evidence. | P1 | Finance consolidation |
| BG-05 | Establish trust in critical enterprise data. | Definitions, quality expectations, lineage and permitted uses may not be consistently visible. | Discoverable, contracted, classified, measured and traceable data. | P0 | All use cases |
| BG-06 | Provide a reliable, recoverable and scalable data-platform foundation. | Data processing can fail, become delayed or consume uncontrolled resources. | Observable workloads, defined recovery behavior and measured capacity. | P0 | All use cases |
| BG-07 | Protect sensitive information and respect regional data-handling boundaries. | Global operations create privacy, residency, access and retention complexity. | Least-privilege access, auditable use, approved transfers and controlled retention. | P0 | All use cases |
| BG-08 | Improve reuse and economic efficiency of data capabilities. | Repeated point-to-point integrations and unmanaged infrastructure create duplication and cost. | Shared data capabilities, automation, workload-aware resource use and transparent cost. | P1 | All use cases |

## Goal definition details

### BG-01 — Financial crime

- **Business intent:** Help authorized financial-crime teams identify and understand potentially suspicious cross-border payment activity.
- **Required business context:** Payment lifecycle, originator, beneficiary, accounts, counterparties, corridor, currency, timestamps and relevant approved risk indicators.
- **Required behavior:** Preserve event history, show rule/feature reasons, link alerts to underlying records and support investigation status tracking.
- **Guardrail:** Demonstration scores and alerts are analytical decision support only. No autonomous real-world action is performed.
- **Stage 2 measurement candidates:** Event-to-alert latency, alert completeness, alert quality, investigation time and data-context completeness. Exact formulas and targets are defined in Stage 2.

### BG-02 — Customer 360

- **Business intent:** Provide a consistent and explainable customer view across approved systems and regions.
- **Required behavior:** Preserve source identifiers, match confidence, survivorship rules, effective dates and unresolved identity conflicts.
- **Guardrail:** Similar names or shared attributes do not by themselves prove two records refer to the same person. Regional usage restrictions remain enforceable.
- **Stage 2 measurement candidates:** Duplicate rate, profile completeness, match precision/recall in synthetic labeled data and profile freshness.

### BG-03 — Credit risk

- **Business intent:** Support comparable portfolio analysis using governed borrower, facility, repayment and exposure information.
- **Required behavior:** Make as-of dates, currency conversions, data provenance and model-feature versions explicit.
- **Guardrail:** The portfolio project does not approve loans or replace a bank's credit policy, model validation or human decision governance.
- **Stage 2 measurement candidates:** Exposure reconciliation, coverage, freshness, missingness and analytical dataset completeness.

### BG-04 — Finance consolidation

- **Business intent:** Support reproducible financial views across legal entities, accounting periods and currencies.
- **Required behavior:** Preserve ledger identifiers, accounting dates, reporting basis, exchange-rate source and reconciliation exceptions.
- **Guardrail:** A translated or aggregated amount must never be presented as reconciled merely because it was successfully transformed.
- **Stage 2 measurement candidates:** Reconciliation coverage, unexplained difference rate, close-data availability and report reproducibility.

### BG-05 — Enterprise data trust

- **Business intent:** Ensure critical data has understandable meaning, known provenance, quality evidence and approved use.
- **Required behavior:** Data contracts, schema versions, catalog metadata, lineage, classification, quality rules and issue records.
- **Guardrail:** A passing technical test alone does not establish business fitness for use.
- **Stage 2 measurement candidates:** Contract coverage, quality-rule pass rate, lineage coverage, issue aging and metadata completeness.

### BG-06 — Platform reliability and scale

- **Business intent:** Operate repeatable data workloads with visible service and data health.
- **Required behavior:** Controlled deployment, orchestration, retries, idempotency, alerting, backup/recovery and workload measurement.
- **Guardrail:** Enterprise scale statements must be distinguished from local measured throughput.
- **Stage 2 measurement candidates:** Pipeline success, freshness, recovery time, backlog age, throughput and resource utilization.

### BG-07 — Privacy and regional handling

- **Business intent:** Protect sensitive data and constrain access and movement according to documented policy assumptions.
- **Required behavior:** Data classification, least privilege, masking/tokenization demonstrations, audit events, retention and regional boundary tests.
- **Guardrail:** The project does not assert that a single control configuration satisfies every jurisdiction. Legal applicability must be validated by qualified professionals in a real institution.
- **Stage 2 measurement candidates:** Access-review coverage, sensitive-field classification, policy-test pass rate and retention-control coverage.

### BG-08 — Reuse and economic efficiency

- **Business intent:** Build reusable domain-aligned capabilities with visible infrastructure and operational cost.
- **Required behavior:** Shared ingestion patterns, common reference data, reusable contracts, resource limits, tags and workload cost estimates.
- **Guardrail:** Local no-cost execution is not presented as a true AWS cost forecast. Cloud estimates must use explicit service assumptions and current pricing at deployment time.
- **Stage 2 measurement candidates:** Reuse ratio, cost per workload, infrastructure utilization and manual operational effort.

## Prioritization notes

P0 does not mean every advanced feature must be implemented in the first coding sprint. It means the platform must establish an acceptable design and evidence path for the capability before the flagship use case is represented as trustworthy. The P1 use cases are designed as extensions of the same foundation. P2 advanced analytics and large-scale stress testing are deferred until a reproducible baseline exists.
