# 02 — Conceptual Data Model

## Purpose

Describe the major banking concepts and business relationships without committing to database tables or vendor-specific data types.

## Core concepts

- **Party:** a person or organization participating in a banking relationship.
- **Customer:** a party accepted as a customer by a bank legal entity or business line.
- **Account:** a contractually maintained account denominated in one currency.
- **Payment:** an instruction to move value from a debit account to a beneficiary or credit destination.
- **Payment Event:** an immutable observation of a payment lifecycle transition.
- **Fraud Alert:** a signal requiring review, with rule/model provenance and eventual disposition.
- **AML Case:** a controlled investigation record linked to relevant customers, transactions and evidence.
- **Loan Facility:** an approved lending arrangement with currency, limits, dates and status.
- **Ledger Journal:** an accounting posting header containing balanced debit and credit lines.
- **FX Rate:** an externally or internally sourced rate for a currency pair, rate type and effective time.

## Conceptual relationships

1. A Party may be linked to one or more Customer relationships.
2. A Customer may be associated with multiple Accounts.
3. An Account may have multiple Parties in different roles, such as owner, joint owner or authorized signer.
4. A Payment has one debit account and one or more lifecycle events; a beneficiary can be represented by a protected token or an internal account reference.
5. A Payment may generate zero or more Fraud Alerts and may be referenced by an AML Case.
6. A Customer may have zero or more Loan Facilities.
7. A Ledger Journal has one or more Journal Lines and must balance within its accounting currency and journal rules.
8. An FX Rate describes a currency pair and effective interval; converted values must retain the rate identity used.

## Business rules

- A payment amount must be positive and accompanied by a currency.
- A payment event is append-oriented evidence; corrections are represented by explicit compensating or correction events, not silent overwrites.
- An account is not assumed to belong to exactly one customer.
- An AML case and fraud alert are not the same entity: one is an investigation case, the other is a risk signal.
- Ledger accounting is authoritative for posted financial balances; payment status alone is not proof of accounting settlement.

## Diagram

See `diagrams/data-models/conceptual-banking-domain.mmd`.
