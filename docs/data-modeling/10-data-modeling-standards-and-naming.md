# 10 — Data Modeling Standards and Naming

## Naming

- Use lowercase `snake_case` for SQL schemas, tables and columns.
- Use singular nouns for canonical entity tables (`customer`, `account`, `payment`).
- Use `_id` for identifiers and `_key` only for declared business/source keys.
- Use `_at` for timestamps, `_date` for dates, `_amount` for monetary measures and `_code` for controlled codes.
- Avoid ambiguous names such as `type`, `value`, `status1` or `misc` without domain qualification.

## Keys and constraints

- Declare a primary key for every persistent table.
- Declare foreign keys where the database is the enforcement boundary.
- Use unique constraints for source identity and idempotency where the semantics are valid.
- Never rely on nullable columns inside a business key without defining null semantics.
- Index based on observed query plans and write cost, not by habit.

## Types

- Use `numeric(precision, scale)` for monetary values.
- Use `timestamptz` for instants and UTC conventions.
- Use `date` for business dates.
- Use constrained codes or reference tables for controlled values.
- Do not store large source payloads in columns intended for high-frequency filters.

## Documentation

Every model must publish owner, definition, grain, keys, relationships, classification, retention, quality rules, freshness, lineage and change compatibility policy.
