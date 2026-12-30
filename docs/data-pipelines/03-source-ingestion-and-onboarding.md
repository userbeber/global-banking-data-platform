# 03 — Source Ingestion and Onboarding Patterns

## 1. Source onboarding checklist

For every source, record: business owner; technical owner; system criticality; geography and residency constraints; data classification; entities/events; primary keys; event-time semantics; update/delete behaviour; extraction API or log capability; expected volume/peak rate; allowed extraction window; source retention; retry/rate-limit behaviour; and reconciliation/control totals.

Obtain written approval for access and extraction. Use synthetic or formally approved masked data in development. Do not scrape operational banking systems or use production credentials in this project.

## 2. Choose the right ingestion pattern

| Pattern | Use when | Required controls |
|---|---|---|
| Full snapshot | Initial bootstrap or small reference dataset | Snapshot timestamp, row count, source watermark, checksum and atomic publish |
| Incremental batch | Source exposes reliable update timestamp or sequence | Watermark, overlap window, dedupe key, late update strategy and periodic full reconciliation |
| CDC | Database log access is approved and consistent change capture is available | Log position/LSN, transaction ordering, tombstones, schema change handling and snapshot-to-log handoff |
| Event streaming | Business events must be consumed promptly by multiple independent consumers | Contract/schema validation, partition key, event identity, offset tracking, replay retention and consumer lag monitoring |
| File/API feed | External or legacy system provides bounded files/endpoints | Manifest, checksum, delivery acknowledgement, idempotent file ID, pagination, rate limits and quarantine |

Do not select streaming simply because the technology is available. Match latency to business value and cost.

## 3. Common ingestion envelope

For every landed item retain the applicable metadata: source system, source entity/topic/file, event or record identifier, source event time, source transaction/offset position, ingestion timestamp, schema identifier/version, batch/run ID, payload checksum, region/residency tag and validation outcome. Do not add fields to the Stage 12 business event contract without a reviewed version change; transport/landing metadata may be held in an envelope or metadata columns separately.

## 4. Watermarks and late data

Maintain per-source high-watermark only after a successful, durable commit. Use a bounded overlap window where source timestamps can arrive late or be corrected. Deduplicate overlapping reads using a stable business/change key. Keep both source event time and platform ingestion time so consumers can distinguish business delays from platform delays.

## 5. Bootstrap and steady state

For CDC-enabled relational sources, use a documented consistent snapshot plus change-log continuation with a verified handoff point. Reconcile the captured snapshot with the CDC stream before declaring steady state. For file feeds, require a producer manifest and reject incomplete or checksum-mismatched files. For event streams, persist offsets/checkpoints only after output commit semantics are satisfied.
