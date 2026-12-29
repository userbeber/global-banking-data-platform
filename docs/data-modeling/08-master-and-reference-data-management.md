# 08 — Master and Reference Data Management

## Master data

Party and Customer are candidate master-data domains. Account and legal-entity identity also require authoritative ownership. Golden-record creation must use approved match, merge, survivorship and stewardship workflows.

## Reference data

Country, currency, payment status, account type, product code, risk grade, fraud disposition, AML case type and regulatory code sets must be versioned and governed.

## Ownership and controls

- Business Data Owners approve meaning and permitted values.
- Data Stewards maintain definitions, valid values, mapping and issue triage.
- Source owners maintain source-to-canonical mappings.
- Platform engineers implement loading, validation, versioning and lineage.
- Security and privacy owners approve classification and access.

## FX rate controls

Every FX rate record identifies base currency, quote currency, rate type, provider, effective timestamp and ingestion timestamp. Consumers must retain the rate identifier and conversion policy used. Spot, closing, average, budget and regulatory rates are not interchangeable.

## Local implementation

The `ref` schema provides country, currency and FX-rate tables. It is a reference foundation, not a complete enterprise MDM product or regulatory reference-data service.
