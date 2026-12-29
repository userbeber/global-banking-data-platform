# 12 — Reliability Test and Evidence Plan

## 1. Required test types

| Test | Purpose | Evidence |
|---|---|---|
| SLI unit tests | Verify formulas, boundary conditions and missing telemetry handling | Test report and deterministic fixtures |
| Availability simulation | Verify outage windows and SLO calculation | Injected timeline and computed result |
| Freshness test | Verify event-time to queryable-time measurement | Source and publication timestamps |
| Completeness test | Detect missing, duplicate and late records | Source manifests, offsets and reconciliation output |
| Batch deadline test | Verify cutoff and failure status | Orchestrator run record |
| Backup/restore test | Prove artifacts can be restored | Backup ID, restore logs, integrity checks and duration |
| Replay/idempotency test | Prove events can be replayed safely | Input/output counts, duplicate checks and offsets |
| Dependency failure test | Validate timeout, retry, circuit breaker and degraded status | Fault-injection logs and recovery timeline |
| DR exercise | Measure actual RTO/RPO for a declared scenario | Incident record, recovered point, service validation and approvals |

## 2. Local evidence

The portfolio implementation should run reproducible local tests with small synthetic data. Store test commands, environment profile, Docker image versions, dataset seed/size, timestamps, output summaries and test results. Avoid publishing real secrets or personal banking data.

## 3. RTO/RPO test method

1. Create a known committed dataset and record event IDs/control totals.
2. Capture a backup and record its creation and committed-watermark times.
3. Simulate a defined failure (for local exercise, stop the relevant service or remove a disposable volume only after ensuring data is recoverable).
4. Start the recovery clock at the declared invocation time.
5. Restore the selected backup and replay events if in scope.
6. Run schema, count, duplicate, referential, reconciliation and access checks.
7. Query the restored data product as a consumer.
8. Stop the clock only after service owner acceptance.
9. Calculate RPO from the last recoverable committed event compared with the incident point.
10. Record gaps, evidence and remediation.

## 4. Test safety

Use isolated test resources and synthetic data. Never perform destructive recovery tests against a production or only copy of data. Define stop conditions and rollback before fault injection.

## 5. Acceptance rule

A target is not “met” because a document states it. It is met only when repeated, timestamped tests under a documented profile demonstrate the result and an accountable owner accepts the evidence.
