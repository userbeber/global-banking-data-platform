# Storage Architecture Documentation

Read the Stage 11 storage architecture documents in numerical order. ADR-0012 records the selected lakehouse approach and its trade-offs. The local DuckDB/Parquet proof of concept demonstrates file-based medallion processing only; it is not an Iceberg table/catalog implementation.

The approved target uses Amazon S3, Apache Iceberg, Parquet and AWS Glue Data Catalog, with Spark-based transformation and Athena/optional Redshift serving. Every AWS feature/runtime combination must be tested and revalidated before deployment.
