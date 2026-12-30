# 05 — Business Glossary and Data Dictionary

## Purpose

A shared glossary prevents products from using the same word with incompatible meanings. A technical dictionary describes the physical representation of governed terms.

## Required glossary fields

Term ID, preferred term, definition, domain, accountable owner role, steward, aliases, valid values, calculation rule, related terms, effective date, status and approval reference.

## Banking term examples

- **Customer:** a party recognized by the bank under approved identity resolution rules; not necessarily identical to a person record in one source.
- **Account:** a contractual or operational account identified within its owning system and mapped to an enterprise account key.
- **Payment event:** an immutable event describing a payment lifecycle occurrence under the Stage 12 event contract.
- **Payment:** a business transaction; distinguish original instruction, event, posting and settlement states.
- **Ledger journal:** an accounting record whose lines must satisfy approved balancing rules.
- **Fraud alert:** a risk signal requiring triage; it is not a confirmed fraud finding.
- **AML case:** an investigation workflow object; an alert is not equivalent to a case or a regulatory filing.
- **Exposure:** a defined credit-risk measure with explicit scope, currency, valuation date and methodology.

## Dictionary requirements

For each field capture logical name, physical name, type, nullability, unit, currency behavior, key role, sensitivity, allowed values, derivation and source lineage. Monetary values must document currency and whether stored in minor or major units. Time fields must document timezone and event-time semantics.

## Change control

A glossary change that changes meaning requires domain owner approval and impact analysis. A physical schema change follows Stage 12 compatibility policy and pipeline release controls.
