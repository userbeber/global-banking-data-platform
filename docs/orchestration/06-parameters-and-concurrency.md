# 06 — Parameters and concurrency

The batch and smoke DAGs validate `max_messages` and `idle_timeout_seconds` through Airflow JSON-schema Params. Batch limit: 1–500; idle timeout: 5–120 seconds. Defaults are deliberately small for this local demo.

The local Airflow profile allows one active run per DAG, one active task per DAG and one LocalExecutor slot. This prevents concurrent DAG runs from competing for the same Stage 16 Kafka consumer group and latest-run pointer. Do not increase concurrency until the pipeline writes isolated run evidence and defines partition/consumer-group coordination.

No secrets are accepted as DAG Params. Pass only non-sensitive execution controls.
