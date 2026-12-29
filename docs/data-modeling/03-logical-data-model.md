# 03 — Logical Data Model

## Design conventions

- Use stable surrogate identifiers for canonical entities.
- Retain source system and source business key for crosswalk and traceability.
- Declare cardinality and optionality explicitly.
- Separate business entities from events and from analytical facts.
- Use effective-from/effective-to where a relationship or attribute changes over time.
- Treat raw source payloads as evidence, not as the canonical contract.

## Logical entities and keys

| Entity | Primary key | Important alternate/source key | Key relationships |
|---|---|---|---|
| Party | PartyId | SourceSystem + SourcePartyKey | One-to-zero-or-one Customer in this reference model |
| Customer | CustomerId | PartyId | One-to-many Accounts via relationship; one-to-many LoanFacilities |
| CustomerIdentifier | IdentifierId | Token + IssuerCountry + Type | Many-to-one Customer |
| Account | AccountId | SourceSystem + SourceAccountKey | Many-to-many Party through AccountPartyRelationship |
| AccountPartyRelationship | RelationshipId | Account + Party + Role + ValidFrom | Many-to-one Account and Party |
| Payment | PaymentId | SourceSystem + SourcePaymentKey; idempotency key | Many-to-one Customer and debit Account |
| PaymentEvent | PaymentEventId | SourceSystem + SourceEventKey | Many-to-one Payment |
| FraudAlert | AlertId | Source alert key to be added per source contract | Many-to-one Payment where a payment exists |
| AMLCase | CaseId | CaseReference | Investigation links are extensible and access-restricted |
| LoanFacility | FacilityId | SourceSystem + SourceFacilityKey | Many-to-one Customer |
| LedgerJournal | JournalId | SourceSystem + SourceJournalKey | One-to-many LedgerJournalLines |
| LedgerJournalLine | JournalLineId | JournalId + LineNumber | Many-to-one LedgerJournal |
| FxRate | FxRateId | Pair + rate type + provider + effective timestamp | References base and quote Currency |

## Logical constraints

- The source-system plus source-key pair is unique for source-originated master records.
- Source identifiers are not assumed to be globally unique across banks, countries or vendors.
- Currency code is mandatory for every monetary amount. For a cross-currency payment, retain the instructed payment amount/currency separately from the debit amount/debit currency and retain the FX-rate identity where a conversion was applied. The payment currency is not assumed to equal the debit account currency.
- Relationship end time must be later than start time.
- A journal line contains a non-negative debit and credit, with exactly one side positive in this simplified model.
- A posted journal must balance at its defined accounting grain; a separate validation process checks this rule.

## Diagram

See `diagrams/data-models/logical-core-entities.mmd`.
