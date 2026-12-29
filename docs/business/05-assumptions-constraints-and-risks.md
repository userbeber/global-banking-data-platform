# 5. Assumptions, constraints and risks

This register separates known project constraints from fictional business assumptions and unresolved risks. It should be updated as evidence is produced.

## 5.1 Assumptions register

| ID | Assumption | Why it is needed | Validation or review point | Status |
|---|---|---|---|---|
| A-01 | Global Banking Group is fictional and all generated data will be synthetic. | Prevents use of real personal or financial information. | Every data generator, fixture, sample and screenshot. | Accepted project rule |
| A-02 | The fictional group operates in Africa, Europe, North America and Asia-Pacific. | Establishes multi-region design complexity. | Source and regional scenarios in Stages 8–14. | Planning assumption |
| A-03 | Planning scale is 50 million customers, 100 million accounts and 100 million transactions per day. | Creates an enterprise-scale architectural target. | Workload model and measured load experiments. | Design assumption, not locally measured |
| A-04 | Fraud/AML is the flagship use case; Customer 360, credit risk and finance consolidation are additional use cases. | Establishes an implementation priority. | Stage delivery and acceptance reviews. | Accepted project decision |
| A-05 | Initial operational sources are simulated systems: core banking, payments, CRM, fraud/AML, lending, general ledger and reference data. | Makes source integration reproducible. | Source contracts and generators in Stage 8. | Accepted project decision |
| A-06 | Local-first development is required; no AWS account or paid AWS service is a prerequisite. | Respects the user's deployment constraint. | Every phase's execution instructions. | Accepted project constraint |
| A-07 | AWS compatibility will be documented separately from local service equivalence. | Avoids claiming local emulation is an AWS deployment. | Architecture and infrastructure documentation. | Accepted project principle |
| A-08 | The user's development machine has approximately 15 GB host RAM and Ubuntu WSL2 currently exposes approximately 7.8 GiB to Linux. | Requires workload-aware service profiles. | Environment diagnostics before each heavy service group. | Observed in Phase 0; re-check if changed |
| A-09 | Kubernetes is optional and not required for the standard laptop profile. | Avoids unnecessary resource pressure. | Optional advanced deployment stage. | Accepted project decision |
| A-10 | Regulatory references are used to motivate technical control demonstrations, not to claim legal compliance. | Prevents misleading portfolio claims. | Governance/security documentation and interview wording. | Accepted project rule |

## 5.2 Constraints register

| ID | Constraint | Design response |
|---|---|---|
| C-01 | Local compute and memory are limited compared with a multinational bank. | Keep datasets small by default; start resource-intensive services in groups; define Docker memory limits; benchmark each profile. |
| C-02 | No real AWS account is available for this project. | Use local services and infrastructure tests; document AWS mappings and deployment steps; label AWS deployment as unexecuted until actually tested. |
| C-03 | No real banking source-system access exists. | Generate deterministic synthetic source data and APIs with explicit schemas and failure scenarios. |
| C-04 | The platform cannot prove real regulatory compliance. | Produce an educational control mapping and test evidence; clearly state legal and certification limitations. |
| C-05 | Large-scale target throughput cannot be assumed from architecture diagrams. | Design workload profiles and run measured tests; publish hardware, data size and test configuration with results. |
| C-06 | The project is developed incrementally. | Maintain phase acceptance criteria and avoid claiming later capabilities before they exist. |

## 5.3 Risk register

| ID | Risk | Likelihood | Impact | Mitigation / response | Evidence to retain |
|---|---|---|---|---|---|
| R-01 | Local machine becomes unresponsive due to too many services running together. | Medium | High | Use service profiles, memory limits, health checks, sequential start/stop procedures and small data. | Resource profile and runbook. |
| R-02 | Synthetic records accidentally resemble real personal or account information. | Low | High | Generate fictional names/identifiers; avoid importing real datasets; scan repository for secrets and personal data. | Generator specification and secret scan results. |
| R-03 | Fraud rules generate too many false positives or miss designed scenarios. | Medium | High | Use labeled synthetic scenarios, rule-level reason codes, test cases and explicit model/rule limitations. | Confusion matrix or rule-test report, scenario definitions. |
| R-04 | Customer identity resolution incorrectly merges distinct people. | Medium | High | Keep match confidence, conservative thresholds, source provenance and a manual-review state. | Match-rule tests and ambiguous-record fixtures. |
| R-05 | Currency or accounting-period errors distort financial outputs. | Medium | High | Store original currency and amount, version FX rates, define as-of timestamps and reconcile accounting totals. | FX fixtures, reconciliation tests and policy notes. |
| R-06 | Cross-region data replication violates the project's own declared handling policy. | Medium | High | Classify fields, define residency zones, test access/transfer policy and minimize replicated personal data. | Regional policy test results and data-flow diagram. |
| R-07 | Data duplication or late-arriving events cause incorrect counts or alerts. | Medium | High | Use stable event IDs, idempotent writes, event-time handling, deduplication tests and replayable input. | Replay test and duplicate/late-event test report. |
| R-08 | Public repository exposes tokens, passwords or local secrets. | Low | High | Keep `.env` ignored, commit only `.env.example`, scan staged changes and rotate any exposed credential immediately. | Secret scanning and repository hygiene checks. |
| R-09 | Portfolio language exaggerates production readiness, scale or compliance. | Medium | High | Label simulation assumptions, publish measured evidence and list unimplemented items transparently. | README status, benchmark reports and interview notes. |
| R-10 | Tooling complexity delays business outcomes. | Medium | Medium | Introduce each technology only when a stated business capability requires it; keep a minimal local profile. | ADRs and phase acceptance criteria. |

## 5.4 Open questions to resolve in later stages

1. Which countries and legal entities are represented in the synthetic scenario, and what data residency assumptions apply to each?
2. Which customer, payment and investigation fields are classified as restricted, confidential or internal?
3. Which payment lifecycle events are available from each simulated source, and what are their semantics?
4. What is the authoritative source for customer identity, account status, payment status, FX rates and general ledger balances?
5. Which business calendars, accounting cutoffs and time-zone conversion rules apply?
6. Which events must be processed in near real time, and which outputs can be batch-based?
7. What retention and deletion behaviors should the simulation demonstrate?

These questions are not blockers for Stage 1. They will be addressed in requirements, source assessment, architecture and governance stages.
