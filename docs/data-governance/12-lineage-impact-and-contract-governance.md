# 12 — Lineage, Impact Analysis and Contract Governance

## Lineage levels

Capture source system → extraction/CDC topic → Bronze object → Silver object → Gold model → published data product → consumer/report/model. Record transformation code version, pipeline run, event/schema version and ownership.

## Impact analysis

Before changing a source, contract, transformation or product, identify downstream consumers, quality rules, privacy restrictions, retention dependencies, reports and operational runbooks. High-risk change requires owner review and tested migration.

## Stage 12 integration

The payment-event contract in Stage 12 is the authoritative event structure. Producers and consumers must honor its version and compatibility rules. Stage 14 adds ownership, classification, quality and lineage metadata; it does not modify the contract schema.

## Lineage quality

Lineage must be sufficiently granular for incident diagnosis, audit, data-subject request handling, deletion, cost attribution and blast-radius analysis. Manual lineage must be identified as manual and reviewed after changes.

## Release gate

No material production change should proceed without impact assessment, migration/backfill plan, consumer communication, rollback/replay design and updated metadata.
