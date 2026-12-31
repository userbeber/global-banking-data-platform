# 05 — Data Quality and Financial Reconciliation

## Critical invariants

- `event_id` is present and unique within the event batch processed by this transformation.
- `currency_code` is a three-character uppercase currency code.
- `amount_minor_units` must parse into an integer and must be non-negative for the current payment-event model.
- Gold groups by currency. EUR, USD and GBP values must never be summed into one cross-currency total.
- Gold event counts and total minor units must match independently calculated golden expectations.

## Why uniqueness must precede aggregation

`COUNT(DISTINCT event_id)` alone does not prevent a duplicated event row from being included twice in `SUM(amount_minor_units)`. The transformation now rejects duplicate event IDs before constructing the Gold table. A future business-approved reversal or multi-event payment model must use distinct event IDs and an explicit event lifecycle rule rather than weakening this invariant.

## Failure handling

A failed critical rule blocks Gold output. The test verifies the error and verifies that the expected Gold file was not created. Do not silently drop or deduplicate financially material rows without a recorded rule, owner and reconciliation evidence.
