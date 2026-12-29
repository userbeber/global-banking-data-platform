# 02 — Data Lake vs Data Warehouse vs Lakehouse

| Dimension | Data lake | Data warehouse | Lakehouse |
|---|---|---|---|
| Storage | Low-cost object/file storage | Managed database/storage optimized for SQL | Object storage with governed table metadata |
| Typical formats | CSV, JSON, Parquet, Avro | Managed native storage; external formats vary | Parquet data files plus Iceberg metadata |
| ACID table transactions | Not inherent to plain files | Usually provided by warehouse | Provided by supported open table format/catalog/engine combination |
| Schema evolution | Application/process responsibility | Warehouse-specific | Table-format capabilities plus governance |
| Raw unstructured data | Strong fit | Often less natural | Strong fit alongside structured tables |
| BI concurrency | Depends on query engine | Strong managed serving options | Depends on query engine; warehouse can complement it |
| Engine interoperability | File-format dependent | Often vendor-specific | Open table metadata improves interoperability, subject to engine support |
| Operations | Easy to start; hard to govern without controls | Managed, but can create storage/compute coupling or export needs | More moving parts: object storage, catalog, table format, compute and maintenance |
| Main risk | Data swamp, duplicate logic, weak controls | Cost, lock-in, data movement, limited raw-data flexibility | Catalog/engine compatibility and table maintenance complexity |

## Assessment for this bank

### Plain data lake

Useful for landing raw evidence and diverse files, but plain Parquet folders alone do not provide transactional table commits, row-level updates, snapshots or a governed table abstraction. Those controls would need to be built around files.

### Warehouse-only

Good for governed SQL analytics and high-concurrency BI. It is less attractive as the sole platform for raw event retention, replay, source evidence, multi-engine data science and open data interchange. It may still be used as a downstream serving layer.

### Lakehouse

Best fit for the shared analytical data foundation because it combines object storage economics and open columnar files with table metadata, snapshots, schema evolution and partition evolution. It introduces catalog, compute compatibility and maintenance responsibilities, so those must be explicitly operated.

## Recommendation

Adopt a lakehouse as the enterprise analytical storage foundation. Keep operational transaction processing in source systems. Add a warehouse/serving layer only when measured consumer concurrency, workload isolation, semantic model or latency needs justify it.
