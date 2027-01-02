# Stage 23 acceptance criteria

- [x] Stage 23 work is performed on `feat/stage-23-data-readiness`, not directly on `main`.
- [x] Package index contains one idempotent Stage 23 entry.
- [ ] Readiness policy distinguishes availability, freshness, completeness and allowed lateness.
- [ ] Freshness/late-arrival thresholds have named business and source owners and explicit approval; no values are invented.
- [x] UTC half-open interval `[start_utc, end_utc)` is validated.
- [ ] Formal banking business-date timezone, calendar and cutoff are approved before business-date partition claims are made.
- [x] Kafka partition set, low/high watermarks, timestamp-to-offset boundaries and group offsets are captured read-only.
- [x] Missing partitions, retention gaps, watermark lag, stale data and offset mismatches fail closed.
- [x] Readiness planning does not poll/consume records, commit offsets, publish objects or trigger DAGs.
- [ ] Dry-run evidence records policy version, source, interval, offsets, watermark and decision reasons.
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

A passing local synthetic test does not prove production SLA, business-calendar correctness or exactly-once processing across Kafka and object storage.
