# Stage 11 Local Lakehouse Proof-of-Concept Fixtures

The CSV files in `source/` are entirely synthetic and intentionally small. `payments.csv` contains six rows, including one duplicate event replay for `EVT-0002`, so the Silver step can demonstrate deterministic idempotent de-duplication.

These files are committed as source fixtures. Generated Parquet files and the JSON validation report are written under `artifacts/lakehouse-poc/` and must remain ignored by Git.
