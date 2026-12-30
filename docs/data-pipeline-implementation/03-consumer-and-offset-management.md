# 03 — Consumer and Offset Management

## Consumer configuration

- `enable.auto.commit=false`.
- `auto.offset.reset=earliest`.
- A stable consumer group is used for predictable resumption.
- Polling is bounded by a maximum message count and idle timeout.
- Each message records topic, partition and offset in its pipeline metadata.

## Acknowledgement sequence

1. Poll source message.
2. Decode and validate.
3. Persist raw valid record to Bronze, or persist invalid record to Quarantine.
4. Transform accepted events.
5. Publish Silver and Gold Parquet.
6. Publish the run manifest.
7. Commit offsets synchronously.

If a failure occurs before step 7, the offset remains unacknowledged. Redelivery is possible and expected under at-least-once semantics.

## Idempotency

Bronze object identity includes source topic, partition and offset. Reprocessing the same Kafka record maps to the same Bronze key. Output files are scoped to a pipeline run; consumers should use manifests and publication status rather than assuming only one run folder exists.
