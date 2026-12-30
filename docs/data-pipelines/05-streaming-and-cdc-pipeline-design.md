# 05 — Streaming and CDC Pipeline Design

## 1. Priority stream

The flagship path is: payment producer -> contract-governed event transport -> durable Bronze evidence -> validated/normalized Silver payment events -> reference/risk enrichment -> Fraud Detection Intelligence output -> AML trigger where applicable -> monitoring and reconciliation.

The Stage 12 `payment-event-v1` schema is the current baseline. The v2 schema is additive according to Stage 12 validation. The deliberately breaking example is a negative test, not a production contract. Implementations must validate against the committed schema files and the Stage 12 compatibility policy.

## 2. Event ordering and keys

Partition streams using a key that preserves ordering for the entity whose lifecycle must be ordered (for example, a payment aggregate key if present and approved in the producer contract). Do not assume global ordering across partitions. Use event identity plus producer-defined sequence/version where available to detect duplicates and stale updates. Define how corrections, reversals and cancellations are represented; never treat them as silent in-place edits.

## 3. Delivery semantics

Design for at-least-once delivery. A consumer may receive an event more than once after restart or retry. Enforce idempotent writes and deduplication at a defined key/window. Coordinate offset/checkpoint advancement with durable output commits. Do not claim end-to-end exactly-once merely because the broker or processor offers an exactly-once feature internally.

## 4. Late and out-of-order events

Retain event time and ingestion time. Use bounded event-time windows for aggregations; define allowed lateness per use case using business requirements. Very late events must enter a correction/reconciliation path rather than being discarded. Recompute affected aggregates or publish adjustment records where the product contract requires it.

## 5. Poison messages and quarantine

Invalid schema, missing required identifiers, impossible values, unsupported versions and enrichment failures must be classified. Preserve raw evidence in a restricted quarantine/dead-letter area, capture error code and processing metadata, alert on material rates, and provide a controlled replay mechanism after correction. Do not loop poison messages indefinitely.

## 6. CDC-specific controls

Preserve source log position/transaction metadata, operation type, source commit time and tombstones. Maintain source transaction order where required. Treat DDL/schema changes as governed events. Validate bootstrap snapshot consistency, log retention headroom and recovery after consumer outage.

## 7. Fraud decisioning boundary

A data pipeline may prepare signals and analytical features; it must not silently become an unapproved real-time payment authorization engine. Decision thresholds, model governance, human review, explainability and fallback behaviour belong to the formally approved fraud/risk decision process.
