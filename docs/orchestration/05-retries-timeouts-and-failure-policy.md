# 05 — Retries, timeouts and failure policy

| Task | Retry policy | Rationale |
|---|---|---|
| Preflight | 2 retries, exponential backoff, bounded max delay | Read-only checks can recover from brief Docker startup or host contention |
| Ensure topic | 1 retry | Topic list/create is idempotent for an existing topic |
| Data sensor | Bounded timeout; reschedule mode | Waits without occupying a worker slot |
| Publish fixture | 0 retries | Publishing is a non-idempotent side effect across separate task attempts |
| Run pipeline | 0 retries | Stage 16 is at-least-once; re-execution needs offset and object-store review |
| Verify outputs | 1 retry | Read-only verification can be retried safely |

All tasks have execution timeouts. Do not add blind retries to the Kafka producer or consumer. A pipeline failure should be investigated using the DagRun ID, task logs, `artifacts/stage16/runs/<run_id>/run-report.json`, Kafka committed offsets and SeaweedFS manifest keys before a manual retry.

Airflow task success means the task process returned successfully. It does not independently prove business freshness or completeness. Freshness SLO instrumentation and alert routing are later operational work.
