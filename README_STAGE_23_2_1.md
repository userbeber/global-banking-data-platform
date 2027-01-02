# GLOBAL BANKING GROUP — STAGE 23.2.1
## Kafka Event-Time Publishing and Read-Only Interval Planning

### Objective

Add explicit producer event-time metadata and safe, read-only Kafka timestamp-lookup planning on top of the Stage 23.1 readiness foundation. This is an additive overlay; it does not replace or modify Stage 16 processing.

### Included components

- `src/global_banking_readiness/event_time.py` — strict UTC parsing and millisecond timestamp conversion.
- `src/global_banking_readiness/kafka_interval.py` — pure candidate-plan evaluation with no Kafka dependency or side effects.
- `src/global_banking_readiness/publisher.py` — pure synthetic-event validation and record preparation.
- `src/global_banking_readiness/kafka_config.py` — reads only the Kafka bootstrap setting, never object-store credentials.
- `scripts/readiness/publish-stage23-event.py` — dry-run by default unless `--confirm-publish` is explicitly supplied; Stage 23 topic only. Topic existence is checked with AdminClient `describe_topics`; it does not use a metadata call that could auto-create an unknown topic.
- `scripts/readiness/plan-kafka-interval.py` — read-only metadata, watermark, committed-offset and timestamp lookup planner.
- `scripts/readiness/create-stage23-topic.sh` — explicit `--confirm-create` gate for the isolated topic; does not publish data.
- Unit tests, config, output schema and operational documentation.

### Installation overlay

Extract this ZIP at the repository root on `feat/stage-23-data-readiness`. It contains only new Stage 23.2.1 files and does not include the original Stage 23.1 policy files or local runtime data.

```bash
cd ~/projects/global-banking-data-platform
unzip -n /path/to/GLOBAL_BANKING_STAGE_23_2_1_EVENT_TIME_KAFKA_PLANNER.zip -d "$PWD"
chmod +x scripts/readiness/*.sh scripts/readiness/*.py
bash scripts/readiness/update-stage23-2-1-package-index.sh
```

### Validate offline first

```bash
source .venv/bin/activate
python -m unittest discover -s tests -p 'test_stage23_event_time_and_kafka_planning.py' -v
python -m compileall -q src/global_banking_readiness scripts/readiness tests/test_stage23_event_time_and_kafka_planning.py
for file in scripts/readiness/*.sh; do bash -n "$file" || exit 1; done
python scripts/readiness/publish-stage23-event.py --dry-run
```

All tests and the dry-run are local/offline. They do not connect to Kafka, create a topic, publish a record or modify offsets.

### Later read-only planner

Only after the dedicated Stage 23 topic has been deliberately created and its configuration verified:

```bash
python scripts/readiness/plan-kafka-interval.py \
  --start-utc 2027-01-01T00:00:00Z \
  --end-utc 2027-01-01T01:00:00Z
```

It produces `CANDIDATES_ONLY` or `BLOCKED`, never READY or authorized. A Kafka timestamp lookup is not a proof of event-time completeness for out-of-order data. Record-level payload filtering and an independent source watermark are still required.

### Explicit write operations — not for installation

Topic creation requires `bash scripts/readiness/create-stage23-topic.sh --confirm-create`. Synthetic publishing requires `python scripts/readiness/publish-stage23-event.py --confirm-publish`. Do not run either command in the current installation/validation step. Publishing the same fixture again can create another record; producer idempotence is not cross-run business deduplication.

### Non-goals and safety

- No Stage 16 topic or consumer-group change.
- No consumer polling, subscription, assignment, seek or offset commit by the interval planner.
- No message publication from unit tests or dry-run.
- No object-store writes, pipeline execution, Airflow trigger or DAG unpause.
- No business-date approval, source-watermark claim, exact-once claim or production-readiness claim.
- No `.env`, credentials, virtual environments, Airflow home, SQLite databases or generated data included.
