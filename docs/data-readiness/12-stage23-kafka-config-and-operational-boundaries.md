# 12 — Stage 23 Kafka configuration and operational boundaries

The committed defaults are in `config/data-readiness/stage23-kafka.json`. The Kafka bootstrap address is read from the process environment or the single `KAFKA_BOOTSTRAP_SERVERS` setting in ignored `infra/local/.env`; the helper does not load or print object-store credentials.

| Setting | Value |
|---|---|
| Bootstrap default | `localhost:19092` |
| Topic | `global-banking.payment.events.stage23.v1` |
| Consumer group | `global-banking-stage23-payment-interval-pipeline` |
| Timestamp type | `CreateTime` |
| Event-time field | `occurred_at` |
| Precision | milliseconds |
| Interval | half-open `[start_utc, end_utc)` |
| Auto-create topics | disabled |
| Execution | disabled |

Do not change the Stage 16 topic, Stage 16 consumer group, existing Kafka offsets, Redpanda data volume or object-store outputs as part of this increment.

The new topic is intentionally separate. Its local one-partition/one-replica development setting is not a production partitioning recommendation. Production partition count, replication, retention, source watermark ownership and throughput must be designed against real workload and recovery requirements.
