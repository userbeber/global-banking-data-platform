# 02 — Service Catalog and Criticality Tiers

## 1. Service catalog

| Service ID | Service / data product | Main consumers | Proposed tier | Business impact if unavailable |
|---|---|---|---|---|
| SVC-001 | Fraud Detection Intelligence | Fraud operations, risk analytics | Tier 1 | Delayed risk signals and investigation prioritization; operational controls must remain in source systems |
| SVC-002 | AML Investigation Intelligence | MLRO, AML investigators, compliance | Tier 1 | Delayed monitoring and case analytics; mandatory manual/alternative procedures may be invoked |
| SVC-003 | Payment Intelligence | Payments operations, reconciliation, analytics | Tier 2 | Delayed payment visibility and reconciliation, not payment authorization |
| SVC-004 | Customer 360 | Relationship managers, service, risk | Tier 2 | Incomplete cross-domain customer view |
| SVC-005 | Credit Risk Intelligence | Credit risk, portfolio management | Tier 2 | Delayed portfolio analytics and monitoring |
| SVC-006 | Financial Consolidation | Group Finance, controllers | Tier 2 / reporting calendar critical | Delayed management consolidation and close activities |
| SVC-007 | Regulatory Reporting | Regulatory reporting and compliance | Tier 1 during approved reporting windows | Risk of missing controlled internal reporting deadlines; statutory deadlines remain governed separately |
| SVC-008 | Shared ingestion, catalog, identity, orchestration and storage | All products | Tier 1 or inherited from highest dependent tier | Multiple products may be affected |

Tier assignment is a proposal. The business impact analysis and dependency mapping must confirm it.

## 2. Tier definitions

| Tier | Intended use | Design expectation |
|---|---|---|
| Tier 1 | High business impact, time-sensitive intelligence or controlled reporting windows | Redundant critical components in production, tested operational workarounds, 24x7 alerting where justified, prioritized recovery |
| Tier 2 | Important enterprise analytics and decision support | Business-hours or extended support agreed by product, monitored batch/streaming, tested backup and restore |
| Tier 3 | Development, experimentation, non-critical analytics | Best-effort availability, lower-cost recovery, no assumption of 24x7 support |

## 3. Tier assignment procedure

The Business Service Owner proposes a tier using impact on customers, financial exposure, regulatory obligations, operational dependencies, time sensitivity and availability of manual workarounds. The Technical Service Owner documents the architecture and cost implications. Risk/Compliance reviews relevant control impacts. The service governance forum approves the final tier.

## 4. Tier inheritance

A shared dependency used by Tier 1 products must be assessed for the maximum downstream impact. It does not automatically inherit a Tier 1 SLO if the product has independent fallbacks, but the dependency owner must document the consumer-specific impact and recovery sequence.

## 5. Exclusions and boundaries

- A data product being unavailable does not mean the core banking source system is unavailable.
- Scheduled source-system outages can affect freshness even when the data platform is healthy.
- Consumers must receive an explicit degraded-data indicator when an upstream source is delayed or incomplete.
- Product-specific SLIs must distinguish platform-caused failures from source-caused delays while reporting both to consumers.
