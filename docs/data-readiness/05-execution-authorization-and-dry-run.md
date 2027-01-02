# 05 — Execution authorization and dry-run boundary

The evaluator in this package is offline and side-effect-free. It reports `NOT_READY`, `POLICY_INCOMPLETE`, or `READY_FOR_REVIEW`.

`READY_FOR_REVIEW` means only that the supplied evidence passed the configured policy checks. It is not an execution permit. The implementation hard-codes `execution_authorized: false`, and the checked-in policy sets `execution.enabled: false`.

Before controlled execution can be enabled, the project must implement:

- an approval reference tied to source, interval, environment, parameters and policy version;
- a separate authorization decision with approver identity and timestamp;
- bounded per-partition offset consumption or another explicit interval selector;
- no automatic retries for non-idempotent publish/consume tasks;
- a run lock or concurrency control over the same logical partition;
- post-run reconciliation and a durable manifest state transition.

Do not unpause the hourly DAG or trigger the manual smoke DAG as part of package installation.
