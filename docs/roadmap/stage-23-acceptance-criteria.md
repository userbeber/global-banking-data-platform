# Stage 23 acceptance criteria

- [x] Each Stage 23 increment is implemented on a dedicated `feat/stage-23-*` branch, not directly on `main`.
- [x] Package index contains one idempotent Stage 23 entry.
- [ ] Readiness policy distinguishes availability, freshness, completeness and allowed lateness.
- [ ] Freshness/late-arrival thresholds have named business and source owners and explicit approval; no values are invented.
- [x] UTC half-open interval `[start_utc, end_utc)` is validated.
- [ ] Formal banking business-date timezone, calendar and cutoff are approved before business-date partition claims are made.
- [x] Kafka partition set, low/high watermarks, timestamp-to-offset boundaries and group offsets are captured read-only.
- [x] Missing partitions, retention gaps, watermark lag, stale data and offset mismatches fail closed.
- [x] Readiness planning does not poll/consume records, commit offsets, publish objects or trigger DAGs.
- [x] Dry-run evidence records policy version, source, interval, candidate offsets, supplied watermark, decision reasons and input fingerprints.
- [x] Stage 23.2.2 synthetic publisher authorization guard rejects publication while local publication is disabled; authorization boundary tests pass.
- [ ] An explicit approval record is required before any execution.
- [ ] Interval-aware consumption enforces per-partition start and exclusive end offsets.
- [ ] Curated output partition identity is deterministic and publication is idempotent under retry/replay.
- [ ] Manifest lifecycle prevents an incomplete output from being treated as published.
- [ ] Currency-level reconciliation and source-to-output counts are verified.
- [ ] One synthetic interval is executed only after readiness, authorization and recovery tests pass.
- [x] Both Airflow DAGs remain paused until all required execution controls are accepted.
- [ ] Stage 23 tests, full local CI and required GitHub checks pass.
- [ ] No credentials, `.env`, Airflow home/venv, generated data, artifacts, logs, local DBs or Terraform state are committed.
- [ ] PR is merged using the established squash-only process and local `main` is synchronized.

## Stage 23.4 increment criteria

- [x] Stage 23.4 has a separate synthetic readiness policy bound to the dedicated Stage 23 topic and consumer group; the Stage 16 policy remains unchanged.
- [x] The offline dry-run verifies source identity, interval identity, Kafka candidate evidence and UTC partition-plan consistency.
- [x] The dry-run output schema requires execution authorization to remain false, approval to remain pending and all declared side effects to remain zero.
- [x] Stage 23.4 threshold ownership and explicit threshold-approval gates are enforced before a plan can reach READY_FOR_APPROVAL.
- [x] Stage 23.4 focused automated tests cover draft policy, positive review path, source mismatch, interval mismatch, tampering and execution safety.
- [x] Stage 23.4 enforces committed-offset alignment even if the supplied policy attempts to disable it.
- [x] Stage 23.4 reconstructed Kafka candidate and UTC partition plans are compared using strict JSON types.
- [x] The output schema strictly validates nested readiness, candidate-partition and UTC partition structures, including diagnostic outcomes.

A passing local synthetic test does not prove production SLA, business-calendar correctness or exactly-once processing across Kafka and object storage.
