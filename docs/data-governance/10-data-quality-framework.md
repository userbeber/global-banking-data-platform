# 10 — Enterprise Data Quality Framework

## Quality dimensions

- **Completeness:** required data is present.
- **Validity:** values conform to types, domains, formats and business rules.
- **Accuracy:** values represent the intended real-world or source fact, assessed against an authoritative reference.
- **Uniqueness:** entities/events satisfy defined duplicate rules.
- **Consistency:** related records and systems agree under documented semantics.
- **Timeliness:** data is available within its approved freshness objective.
- **Integrity:** relationships, balances and control totals satisfy invariants.

## Rule design

Every rule must identify asset and field, dimension, business rationale, executable expression or test method, severity, threshold, owner, detection stage, remediation route and evidence location.

## Quality gates

- Bronze: source fidelity, ingestion completeness, schema/contract validation and immutable capture evidence.
- Silver: standardized types, valid keys, deduplication, referential checks, accepted domain values and quarantine.
- Gold: product grain, business semantics, reconciled totals, freshness and consumer contract.
- Publication: block or qualify release according to severity and approved policy.

## Scores

A quality score must disclose denominator, weighting, excluded records, measurement window and severity. Do not let a high average hide a critical failed rule. Critical payment, ledger, AML and regulatory controls require explicit pass/fail gates.

## Defect management

Classify defects, quarantine unsafe rows, notify the owner, preserve source evidence, repair upstream where possible, replay idempotently and close only after retest.
