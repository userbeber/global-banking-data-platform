# 05 — Canonical Entity Model and Relationships

## Canonical model responsibilities

The canonical model creates stable enterprise meaning across heterogeneous source systems. It does not erase source-specific evidence or pretend all source systems use identical definitions.

## Identifier strategy

- Generate an enterprise surrogate UUID for each canonical Party, Customer, Account, Payment and Facility.
- Retain the source system and source business identifier for every source-originated entity.
- Maintain explicit crosswalks when a source key changes or multiple source records are resolved to one master entity.
- Never use email address, telephone number, national identifier or account number as a universal primary key.
- Tokenize sensitive source identifiers before they enter broad analytical environments.

## Relationship model

- Party and Customer are separate: a party can exist before onboarding and may participate in several roles.
- Account-to-Party is many-to-many and effective-dated.
- Payment-to-PaymentEvent is one-to-many and append-oriented.
- Payment-to-FraudAlert is one-to-many; alerts preserve model/rule version and disposition history.
- Customer-to-LoanFacility is one-to-many.
- LedgerJournal-to-LedgerJournalLine is one-to-many.

## Reconciliation and survivorship

Entity resolution must use governed matching rules, confidence scores, review queues and survivorship precedence. Do not automatically merge records solely because names or addresses match. Record merge/unmerge history and retain source lineage.

## Local DDL coverage

The local DDL implements the core relationship subset. Full customer golden-record survivorship, cross-legal-entity identity resolution, detailed AML evidence associations and source-key crosswalk history are documented target extensions.
