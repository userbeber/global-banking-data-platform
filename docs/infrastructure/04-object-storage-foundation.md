# 04 — Local Object Storage Foundation

## Choice

Use SeaweedFS `weed mini` as a single-node, S3-compatible object-storage endpoint for local engineering exercises. The local image tag is pinned to `4.59` for repeatability in this package.

## Endpoint and layout

S3 API: `http://127.0.0.1:8333`. Default bucket: `banking-lakehouse`.

Suggested object prefixes:
- `bronze/source_system=<name>/ingest_date=YYYY-MM-DD/`
- `silver/domain=<domain>/entity=<entity>/`
- `gold/product=<product>/business_date=YYYY-MM-DD/`
- `quarantine/source_system=<name>/reason=<reason>/`
- `control/manifests/`, `control/reconciliation/`, `control/checkpoints/`

## Persistence

The container stores data in the named volume `gbg-seaweedfs-data`. Stopping the service does not delete the volume. This is a local lab volume, not a backup or durable disaster-recovery copy.

## Security boundary

Credentials are local synthetic credentials loaded from an ignored `.env` file. Ports bind to loopback. Do not store real bank data, real credentials or production data in this service.
