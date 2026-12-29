# 13 — Data Vault and Integration Considerations

## When Data Vault may help

Data Vault 2.0 patterns can support historized integration across many source systems where source traceability, parallel loading and audit reconstruction are strong requirements. Hubs represent stable business keys, Links represent relationships, and Satellites capture descriptive history and source context.

## Why it is not the default serving model

A Data Vault is not automatically the best serving model for BI, ML or operational APIs. It often requires downstream business vault and dimensional/product models. It increases object count and transformation complexity.

## Decision for this portfolio

Use a canonical entity/event model in Silver and product-specific dimensional models in Gold as the primary teaching path. Document Data Vault as an optional integration pattern for selected domains if source churn, auditability and historization justify the added complexity.

## Controls

Any adopted pattern must preserve source identity, load timestamp, record source, hash/change detection semantics, late-arrival treatment and reprocessing idempotency. Compare complexity and query performance using representative workloads before adopting it.
