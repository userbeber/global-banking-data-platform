# 06 — Producer and consumer responsibilities

## Producer

- Publish only records conforming to an approved schema.
- Populate stable event identity and correct business event time.
- Preserve semantic meaning and units across versions.
- Register schema before publishing data that uses it.
- Keep a replayable source or documented recovery method where the service tier requires it.
- Notify consumers before incompatible changes.
- Provide synthetic examples and operational runbooks.

## Consumer

- Resolve schema by registry identity/version or governed contract ID.
- Validate payloads at the agreed trust boundary.
- Handle duplicates idempotently.
- tolerate permitted additive fields and unknown enum values according to the contract.
- Monitor rejected records and quarantine rather than silently dropping them.
- Register usage and owner contact details.
- Avoid interpreting event arrival order as business order unless explicitly guaranteed.

## Platform

- Authenticate producers and consumers.
- Enforce schema registration and compatibility policy.
- Record schema changes and validation results.
- Provide dead-letter/quarantine handling and replay controls.
- Restrict access to sensitive payloads and audit schema administration.
