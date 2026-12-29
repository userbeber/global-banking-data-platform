# 13 — Data Flow and Trust Boundaries

## 1. End-to-end payment data flow

```mermaid
sequenceDiagram
  participant P as Payment Source
  participant K as Kafka / Ingestion
  participant B as Bronze Landing
  participant S as Silver Processing
  participant G as Gold Payment Product
  participant F as Fraud/AML Consumer
  P->>K: Publish payment lifecycle event
  K->>B: Persist source event and envelope
  B->>S: Parse, validate, deduplicate and standardize
  S->>G: Apply business rules and reference enrichment
  G->>F: Expose governed payment event/product
  F-->>G: Publish approved alert/outcome reference
  Note over B,G: Preserve event ID, event time, ingestion time, schema version and lineage
```

## 2. Trust zones

- External/partner zone: untrusted payloads; validate and quarantine.
- Source application zone: source-controlled identity and interfaces.
- Ingestion zone: authenticated transport, schema validation and rate limiting.
- Raw/landing zone: restricted write/read access; immutable evidence.
- Curated data zone: policy-filtered and quality-validated products.
- Restricted data zone: direct identifiers, AML case details and highly sensitive joins.
- Consumption zone: authorized BI, APIs, ML and regulatory outputs.
- CI/CD and administration zone: controlled deployment and privileged operations.

## 3. Sensitive data handling

Data must be classified before broad distribution. Tokenize or pseudonymize stable identifiers where possible. Keep token-to-identity mapping in a restricted zone. Avoid leaking sensitive data via logs, metrics labels, exception messages, topic names, file paths or test fixtures.

## 4. Cross-region flow

A cross-region transfer is not automatic. Require dataset classification, purpose, destination, jurisdictional approval, minimization, encryption, recipient access controls and transfer logging. Where regional residency prohibits centralization, process in-region and publish approved aggregates or permitted product outputs to the global layer.

## 5. Reprocessing and provenance

Every run records source offsets/watermarks, input object IDs, code version, contract/schema version, reference-data version, processing time, output snapshot and quality result. Reprocessing creates a traceable new run and must not erase prior evidence.

## 6. Trust boundary tests

Test invalid signatures/credentials, malformed schema, oversized payload, replayed event, unauthorized region, restricted-field access, log redaction, API rate-limit bypass and unapproved export path.
