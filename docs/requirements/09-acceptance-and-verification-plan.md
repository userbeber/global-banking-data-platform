# 09 — Acceptance and verification plan

## 1. Verification vocabulary

- **Test:** execute software or a pipeline and compare actual with expected behavior.
- **Inspection:** examine a document, configuration, schema, code or evidence artifact.
- **Analysis:** use calculation, model or benchmark to evaluate a requirement.
- **Demonstration:** show an end-to-end workflow under stated conditions.

Each requirement names its verification method. A passing test does not replace a required governance or legal approval.

## 2. Test levels

| Level | What it proves | Example |
|---|---|---|
| Unit | A small function or transformation behaves correctly. | Currency normalization, dedup key, risk feature. |
| Contract | Producer and consumer agree on schema and semantics. | Payment event schema compatibility. |
| Integration | Connected components exchange and persist data correctly. | Kafka consumer to Bronze storage. |
| End-to-end | Business flow completes across the platform. | Payment event to fraud Gold record and alert. |
| Data quality | Records satisfy configured rules and failures are dispositioned. | Completeness, uniqueness and reconciliation. |
| Security | Access and protective controls work as intended. | Unauthorized role denied restricted dataset access. |
| Performance | Service meets a target under a documented workload. | p95 event availability at specified input rate. |
| Resilience / recovery | Service recovers after a controlled failure. | Restore and replay after disposable test-volume loss. |
| UAT | Business owner accepts output for intended workflow. | Investigator reviews synthetic case evidence. |
| Regression | Existing behavior remains correct after change. | Golden payment and ledger fixture suite. |

## 3. Release gates

1. **Requirements gate:** scope, owners, priority, traceability and acceptance criteria are approved.
2. **Design gate:** architecture, data contracts, threat/privacy considerations and operational design are reviewed.
3. **Build gate:** code review, static checks, unit tests and contract compatibility pass.
4. **Integration gate:** integration, data-quality and security tests pass; failure paths are exercised.
5. **Acceptance gate:** E2E/UAT evidence is accepted by the product owner; material exceptions are approved.
6. **Operations gate:** monitoring, alerting, runbooks, backup/restore and rollback have evidence.
7. **Release gate:** version, changelog, deployment plan and rollback owner are recorded.

## 4. Acceptance evidence template

For each requirement record: requirement ID; build/release ID; test case ID; environment; test data version; input volume; start/end time; expected result; actual result; pass/fail; defect/exception; evidence link; tester; reviewer; execution timestamp.

## 5. Portfolio-specific acceptance principles

- Use synthetic, reproducible fixtures and document how they were generated.
- A benchmark report must state the actual hardware and runtime limits.
- Do not claim production scale from a small local test.
- Do not claim regulatory certification from a checklist or demo.
- A fraud alert is not confirmed fraud; an AML alert is not proof of criminal activity.
- No real payment, account block, adverse credit action or regulatory submission is performed.
- A failed critical control blocks the release even when aggregate test pass rate is high.

## 6. Example acceptance criteria for the flagship slice

| Criterion | Pass condition |
|---|---|
| AC-001 Payment ingestion | Synthetic payment events carry event ID, version, source, event time and correlation ID. |
| AC-002 Replay safety | Replaying the same event range does not create duplicate curated payment records. |
| AC-003 Data quality | Invalid required fields are quarantined with rule ID and reason; valid records proceed. |
| AC-004 Fraud feature provenance | Every score records feature/model/rule version and input data-as-of timestamp. |
| AC-005 Access control | An unauthorized test role cannot read restricted customer or case fields. |
| AC-006 Lineage | A served fraud record can be traced to source event and transformation run. |
| AC-007 Monitoring | Pipeline failure and stale-data condition produce an observable status and alert event. |
| AC-008 Safe behavior | No automated payment execution, account blocking or regulatory filing is invoked. |

## 7. Defect severity and exceptions

Critical: data exposure, unauthorized access, corrupted or unreconciled critical financial output, unsafe external action, or loss of required audit evidence. High: major product function unavailable or material data quality failure. Medium: degraded function with workaround. Low: cosmetic/documentation issue. Severity and release impact are assigned by the appropriate owner; no team may self-approve an exception for its own control failure.
