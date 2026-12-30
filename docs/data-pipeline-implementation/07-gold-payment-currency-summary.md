# 07 — Gold Payment Currency Summary

## Grain

One row per `currency_code` per pipeline run.

## Measures

- `payment_event_count`
- `total_amount_minor_units`
- `pipeline_run_id`

## Currency safety

Aggregation is grouped by currency. USD, EUR, GBP and other currencies are never summed into one cross-currency total. No FX rate is applied. The amount in minor units remains the auditable numeric measure; major-unit display conversion requires currency exponent reference data for a general multi-currency implementation.
