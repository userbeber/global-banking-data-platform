# 02 — Kafka Topic and Event Production

## Topic

`global-banking.payment.events.v1`

One partition and one replica are used for this local single-broker proof of concept. Production partition strategy requires throughput, ordering, key distribution and consumer parallelism analysis.

## Producer controls

The producer uses `acks=all`, idempotent producer mode and event ID as the Kafka key. It attaches content-type and contract-version headers. Delivery callbacks are checked; the script exits non-zero if the broker reports an error.

## Event source

Use `data/contracts/examples/payment-event-v1-valid.json`. The fixture is synthetic and must validate against `schemas/json/payment-event-v1.schema.json` before publication.

## No schema registration claim

The client places a contract version header and validates against a local schema file. It does not register the JSON Schema with Redpanda Schema Registry. Registry registration and compatibility enforcement are separate future work.
