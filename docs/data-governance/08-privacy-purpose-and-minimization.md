# 08 — Privacy, Purpose Limitation and Minimization

## Design objective

Use personal data only for an approved, specific purpose and only to the extent necessary. Engineering teams must obtain determinations from Privacy, Legal and Compliance for each relevant jurisdiction; this document is a control design, not legal advice or proof of compliance.

## Required privacy record

Record data subject categories, data elements, processing purpose, jurisdiction, source, recipient, lawful/approved basis as determined by the organization, retention, residency, transfer conditions, access groups, masking/tokenization and assessment reference.

## Lifecycle controls

- **Collection:** approve source, purpose and minimum field set before ingestion.
- **Use:** enforce permitted purpose and role; do not reuse AML, fraud or credit data for unrelated use without review.
- **Sharing:** document recipients, interfaces, jurisdiction and contractual safeguards where applicable.
- **Analytics:** prefer aggregation, pseudonymization or tokenization where business requirements permit.
- **Testing:** use synthetic data; never use real banking data for this local project.
- **Change:** reassess when a new field, purpose, recipient, linkage or jurisdiction is introduced.

## Privacy risk assessment

High-risk processing must be assessed by the appropriate privacy function before release. Consider profiling, automated decisions, large-scale sensitive data, cross-border processing, re-identification and vulnerable data subjects where relevant.

## Rights and requests

Define verified intake, identity verification, routing, search, response, exception and evidence workflows for applicable data-subject requests. A technical deletion request must account for replicas, extracts, caches, backups and legal holds under approved policy.
