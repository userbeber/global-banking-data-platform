# 16 — Capacity, Cost and Performance Model

## Capacity model

Estimate table growth from source row/event rates, average encoded record size, retention, compression, update/delete rate, replication and snapshot retention. Separate logical bytes, physical bytes, metadata, temporary compaction space and backup/replication overhead.

A basic planning model is:

`Stored bytes ≈ daily records × average compressed bytes per record × retention days × copy/replication factor`

The formula is a first estimate; measure Parquet compression, file count, manifests, snapshots and rewrite amplification using representative data.

## Cost dimensions

- S3 storage class and retained bytes.
- Request and retrieval charges.
- Glue/EMR compute runtime and worker type.
- Athena bytes scanned / query execution.
- Redshift managed compute/storage when used.
- Data transfer and cross-region replication.
- Catalog, logs, metrics, keys and secrets.
- Operations, on-call, testing and maintenance.

## Performance benchmark plan

Record: dataset rows and bytes, file count, average/percentile file size, partition distribution, compaction duration, bytes scanned, cold/warm query latency, concurrent query count, write throughput, failed/retried commits and cost per workload.

Do not publish performance claims from the five-row Silver fixture. Build a configurable synthetic generator and representative benchmark at a later implementation stage; document hardware and repeatability.
