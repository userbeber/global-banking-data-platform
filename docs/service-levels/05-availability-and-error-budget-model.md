# 05 — Availability and Error-Budget Model

## 1. Availability examples

Assume a 30-day calendar month and continuous 24×7 service window (43,200 minutes). Approximate downtime budgets are:

| Availability SLO | Unavailability fraction | Approximate monthly error budget |
|---:|---:|---:|
| 99.0% | 1.0% | 432 minutes (7 h 12 min) |
| 99.5% | 0.5% | 216 minutes (3 h 36 min) |
| 99.9% | 0.1% | 43.2 minutes |
| 99.95% | 0.05% | 21.6 minutes |
| 99.99% | 0.01% | 4.32 minutes |

These examples use a fixed 30-day month. Actual calendar months have 28–31 days, so calculate the budget from the real eligible service window.

## 2. Formula

`error_budget_minutes = eligible_service_minutes × (1 − SLO_target)`.

`budget_consumed = observed_bad_minutes / error_budget_minutes`.

For request-based SLOs, the budget is the allowed number of bad eligible requests, not minutes.

## 3. Worked example

A continuous 30-day service with a 99.9% SLO has 43,200 eligible minutes. Its error budget is 43.2 minutes. If qualifying unavailability totals 12 minutes, consumption is `12 / 43.2 = 27.78%`. The service has approximately 31.2 minutes remaining for that window.

## 4. Maintenance and exclusions

The product's public/consumer contract must specify whether planned maintenance is included. Internal reliability reporting should show total user-impacting interruption even if the contract has a narrowly defined exclusion. Never schedule maintenance to hide reliability problems. Preserve the raw incident timeline and separately report contract-adjusted availability.

## 5. Partial degradation

Define whether a product is fully unavailable, partially unavailable or degraded. For example, a customer profile endpoint may be reachable while one regional source is stale. A binary healthy/unhealthy status is insufficient; use per-domain freshness and completeness indicators.

## 6. Error-budget dashboard

Display target, observed SLI, remaining budget, burn rate, trend, incidents, top contributing dependencies, and whether the service is in normal, caution or exhausted state. Keep historical values immutable and explain SLO changes with effective dates.
