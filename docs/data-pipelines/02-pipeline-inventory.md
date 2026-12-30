# 02 — Pipeline Inventory and Prioritization

The authoritative machine-readable register is `pipeline-inventory.csv`. This document explains priority and operating conventions.

## Priority tiers

- **P0 — Critical payment/risk path:** payment lifecycle and fraud signal pipelines. Failures require rapid incident response, bounded recovery and explicit downstream decisioning fallback.
- **P1 — Material business operations:** customer/account conformance, AML case enrichment, credit risk features and general-ledger processing.
- **P2 — Scheduled analytics and reference:** portfolio snapshots, FX/reference data, consolidated reporting and regulatory preparation. These remain controlled and deadline-bound even when not streaming.

Priority is not permission to bypass controls. A P0 record that fails contract or financial validation is quarantined, not forced into trusted data.

## Inventory fields

Every pipeline entry records a stable identifier, business purpose, source domain, ingestion pattern, trigger/cadence, expected latency class, output layer/product, dependency, owner role, failure route and recovery approach. Fill exact numerical SLOs from the approved Stage 7 reliability schedule before production implementation.

## Initial pipeline catalogue

| ID | Pattern | Purpose | Main outputs | Priority |
|---|---|---|---|---|
| `PL-PAY-STREAM-001` | Event stream | Payment lifecycle event capture and contract validation | Bronze payment events; quarantine | P0 |
| `PL-FRAUD-STREAM-001` | Stream enrichment | Join payment events to approved risk signals and publish fraud features/alerts | Silver payment-risk events; Fraud product | P0 |
| `PL-AML-TRIGGER-001` | Event + micro-batch | Trigger AML review candidates from suspicious activity signals | AML investigation feed | P0/P1 by use case |
| `PL-CUSTOMER-CDC-001` | CDC | Capture customer/account changes and retain history | Bronze CDC; Silver conformed customer/account | P1 |
| `PL-CUSTOMER-SNAP-001` | Batch | Build daily Customer 360 snapshot | Customer 360 Gold | P1 |
| `PL-PAY-RECON-001` | Batch | Compare payment events, statuses and settlement controls | Payment reconciliation outputs | P0 |
| `PL-CREDIT-BATCH-001` | Batch | Calculate portfolio and borrower risk features | Credit Risk Gold | P1 |
| `PL-GL-BATCH-001` | Batch/CDC | Process posted journals and accounting balances | Finance Silver/Gold | P1 |
| `PL-FX-REF-001` | Batch | Load approved FX/reference rates with effective dates | Reference Silver | P1 |
| `PL-FIN-CONS-001` | Batch | Consolidate regional ledgers and currency translations | Financial Consolidation Gold | P1 |
| `PL-REG-REPORT-001` | Batch | Prepare controlled jurisdiction-specific reporting datasets | Regulatory Reporting Gold/exports | P1/P2 by deadline |

See the CSV register for dependencies and failure routes. The list is a starting design inventory; source owners must confirm actual source capabilities and business calendars.
