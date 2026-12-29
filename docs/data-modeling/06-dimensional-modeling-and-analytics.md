# 06 — Dimensional Modeling and Analytics

## Purpose

Design business-friendly analytical models with explicit, stable grain. Dimensions provide descriptive context; facts record measurable business events or periodic states.

## Initial star-schema candidates

| Fact | Declared grain | Example measures | Dimensions |
|---|---|---|---|
| FactPayment | One row per canonical payment | Payment amount, reporting amount, fee amount where available | Date, Customer, Account, Currency, Region/Legal Entity |
| FactAccountDailyBalance | One row per account, date and balance type | End-of-day balance | Date, Account, Customer where attribution is governed, Currency |
| FactLedgerLine | One row per posted ledger journal line | Debit amount, credit amount | Date, Currency, Legal Entity, Account Code |
| FactFraudAlert | One row per fraud alert | Risk score, confirmed-fraud indicator, investigation duration | Date, Customer, Payment, Rule/Model |

## Grain rules

- State the grain in a sentence before selecting columns.
- Do not combine payment-level facts with payment-event-level rows without an explicit bridge or aggregation.
- Do not sum balances across currencies without conversion to an explicitly named reporting currency and rate basis.
- Count distinct payments using the canonical payment key, not event rows.
- Preserve additive, semi-additive and non-additive measure semantics.

## Local implementation

`sql/ddl/003_analytics_dimensions_and_facts.sql` creates basic Date, Customer and Account dimensions plus payment, daily balance and ledger-line facts. The design is intentionally small; additional conformed dimensions for legal entity, geography, model version and regulatory reporting are target extensions.

## Diagram

See `diagrams/data-models/analytics-star-schema.mmd`.
