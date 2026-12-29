# 01 — Enterprise Architecture Vision and Principles

## 1. Vision

Build a secure, governed, observable, multi-domain banking data platform that turns operational banking data into trusted data products for Customer 360, payments, fraud, AML, credit risk, financial consolidation and regulatory reporting.

The platform will support global operations across Africa, Europe, North America and Asia-Pacific. It will account for regional data-residency requirements, multiple currencies, time zones, languages, source-system differences and jurisdiction-specific controls.

## 2. Architecture objectives

- Decouple analytical workloads from operational banking systems.
- Support both event-driven and batch ingestion.
- Preserve immutable source evidence and reproducible transformations.
- Provide reusable, governed data products with named owners and contracts.
- Separate sensitive identity data from broad analytical access.
- Make lineage, quality, freshness and reconciliation observable.
- Recover data and services according to approved RTO/RPO tiers.
- Keep the local demonstration executable on the available workstation.
- Provide a credible AWS target design without requiring AWS spend to complete the portfolio.

## 3. Architecture principles

| ID | Principle | Practical consequence |
|---|---|---|
| AP-01 | Business outcome first | Every major component maps to a goal, KPI, requirement or data product. |
| AP-02 | Domain ownership, common standards | Domains own meaning and quality; the platform team supplies guardrails and shared capabilities. |
| AP-03 | Contract-first data exchange | Producers publish versioned schemas, semantics, quality rules and compatibility policy. |
| AP-04 | Preserve raw evidence | Bronze data is immutable or append-only with controlled corrections and retention. |
| AP-05 | Least privilege by default | Every access path is authenticated, authorized, logged and scoped. |
| AP-06 | Privacy by design | Minimize, tokenize, mask or segregate sensitive data according to purpose and jurisdiction. |
| AP-07 | Reproducible engineering | Code, infrastructure, contracts and transformations are version-controlled and tested. |
| AP-08 | Observable by design | Pipelines emit technical, operational, freshness, quality and lineage signals. |
| AP-09 | Resilience is tested | Recovery objectives are claims only after successful restore and recovery exercises. |
| AP-10 | Cost-aware simplicity | Prefer the simplest architecture that meets an explicitly measured requirement. |
| AP-11 | Open formats and portability | Use Parquet, Iceberg where appropriate, SQL, Python and documented interfaces to reduce lock-in. |
| AP-12 | Scale by evidence | Scale-out decisions follow representative tests; local measurements are not extrapolated uncritically. |

## 4. Architectural guardrails

1. No production customer or payment data may be used in the portfolio. Use synthetic records only.
2. No secret, token, certificate or private key is committed to Git.
3. No direct analytical query workload may run against a production core-banking database without explicit source-owner approval and capacity controls.
4. Payment and ledger amounts must retain currency, precision, scale, sign, business date and source reference.
5. Event time and ingestion/processing time must be represented separately.
6. Every curated product must have an owner, consumer, contract, quality policy, classification and support model.
7. Regulatory report datasets must be reproducible and traceable to approved source and transformation versions.
8. Local Compose services are not described as production-grade HA.

## 5. Architecture governance

The Architecture Review Board (ARB) reviews cross-domain standards, material technology choices, security exceptions, data-residency patterns and changes that affect multiple products. Domain architects and product owners review domain-specific decisions. ADRs record context, options, decision, consequences and review triggers.

## 6. Success measures

- Traceability coverage: percentage of platform capabilities mapped to requirements and data products.
- Contract coverage: percentage of published interfaces governed by versioned contracts.
- Lineage coverage: percentage of curated outputs with source-to-consumption lineage.
- Quality observability: percentage of critical datasets with executable quality checks.
- Recovery evidence: percentage of critical tiers with a successful, dated restore test.
- Cost transparency: percentage of workloads with owner, environment and cost-allocation tags.
