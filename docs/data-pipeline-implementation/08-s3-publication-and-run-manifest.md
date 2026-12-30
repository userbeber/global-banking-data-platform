# 08 — S3 Publication and Run Manifest

The pipeline writes Bronze, Silver, Gold and manifest objects to the existing local S3 bucket.

## Object zones

- `bronze/payments/`
- `silver/payments/`
- `gold/payment_currency_summary/`
- `quarantine/payments/`
- `control/manifests/`

## Manifest content

Run ID, start/end time, source topic, consumer group, message count, valid count, invalid count, duplicate count, S3 keys, local artifact paths, row counts, totals by currency and completion status.

The manifest contains operational metadata, not authentication material or full payment payloads. The output verifier uses the latest local manifest to check the referenced artifacts.
