# 04 — Batch Pipeline Design

## 1. Standard batch lifecycle

1. Resolve business date, region, source window and execution parameters.
2. Acquire a run ID and a source watermark/snapshot reference.
3. Verify source availability, schema, file manifest and expected control metadata.
4. Extract to a run-scoped immutable Bronze location.
5. Validate record structure and quarantine invalid rows with reason codes.
6. Transform to Silver: types, standard codes, dedupe, history, referential and semantic checks.
7. Reconcile source/target counts and financial control totals.
8. Publish Gold using an atomic/transactional table commit or versioned output followed by a controlled pointer switch.
9. Record run metrics, lineage, input/output versions and business date.
10. Notify consumers only after publication and mandatory controls succeed.

## 2. Incremental processing

Use a stable watermark plus an overlap window where needed. Persist the committed watermark only after all required Silver/Gold writes and control checks succeed. A failed run must be restartable without skipping data. Store run metadata separately from business facts.

## 3. Backfills

Backfills require an explicit range, reason, requester, approver, expected resource impact and downstream notification. Write to a controlled backfill run partition or table snapshot. Recompute affected downstream products in dependency order. Do not overwrite a previously certified regulatory or financial output without a versioned correction process.

## 4. Schedule classes

- Intraday/hourly: selected GL, settlement and AML enrichment feeds where the business process requires it.
- Daily: customer/account snapshots, loan/credit portfolio metrics and daily risk features.
- Periodic/close: FX reference snapshots, regional consolidation and month-end regulatory datasets.
- Event-triggered: file arrival and approved source publication events.

Exact schedules are governed by source availability, regional calendars and Stage 7 service objectives, not by an arbitrary universal cron time.

## 5. Concurrency and dependencies

Avoid launching multiple writers against the same logical table/partition unless the table format and write design support safe concurrency. Partition by commonly filtered business date/region where it supports workload and retention; avoid high-cardinality customer/account IDs as partition keys. Use bounded concurrency to protect upstream sources and local resources.
