# 05 — Bronze Raw Ingestion

## Objective

Preserve original source event bytes with source coordinates and ingestion date.

## Object key

`bronze/payments/topic=<topic>/partition=<partition>/offset=<offset>/event.json`

A stable source coordinate makes a re-delivered source record overwrite the same Bronze object instead of creating an unbounded duplicate object for that offset.

## Metadata

Store pipeline run ID, source topic, partition, offset, event ID and payload SHA256 in S3 object metadata where supported. Preserve original JSON as object content.

## Quarantine

`quarantine/payments/topic=<topic>/partition=<partition>/offset=<offset>/rejection.json` stores rejected source bytes and a reason document. Quarantine write must succeed before a poison message offset can be committed.
