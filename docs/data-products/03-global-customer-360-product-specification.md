# 03 — DP-001 Global Customer 360 Product Specification

## Product identity

- **Product ID:** DP-001
- **Name:** Global Customer 360
- **Domain:** Customer
- **Status:** Defined; implementation pending
- **Proposed criticality:** Tier 1
- **Business owner role:** Global Head of Customer / designated customer-domain executive
- **Data owner role:** Customer Data Owner
- **Steward role:** Customer Data Steward
- **Technical owner role:** Customer Data Product Owner / Domain Data Engineering Lead

## Purpose and consumers

Provide a governed, time-aware view of a customer or legal party across regions, source applications, relationships, accounts, and customer-service interactions. It supports customer service, relationship management, permitted risk review, customer analytics, and context for fraud/AML investigations. It is not an unrestricted master copy of every source attribute.

## Main consumer decisions

- Identify the correct customer party and its linked source records.
- Understand customer-to-account and customer-to-legal-entity relationships.
- Review approved profile, KYC status, residency, and relationship attributes.
- Segment customers using approved analytical attributes.
- Supply authorized customer context to payment, fraud, AML, and credit products.

## Inputs and upstream dependencies

- Core Banking System: party, account, branch, and relationship records.
- CRM: customer relationship and service attributes.
- KYC/customer onboarding system: identity and due-diligence status.
- Reference data: country, legal entity, branch, customer type, and status mappings.
- Source metadata: source identifier, source event time, ingestion time, and record version.

## Output entities and grain

- **Customer Party:** one mastered party identity per survivorship/identity-resolution policy, with links to source identifiers.
- **Customer Identifier Link:** one source identifier-to-party relationship, with confidence and effective dates where applicable.
- **Customer Account Relationship:** one party-to-account relationship per role and effective period.
- **Customer Profile Snapshot:** one party per approved snapshot time and regional scope.
- **KYC Status History:** one status transition per party, control type, and event time; restricted attributes remain in the controlled zone.

The exact physical model and golden-record survivorship rules will be completed in Stage 10. Ambiguous identity matches must remain explicitly unresolved or low-confidence; do not silently merge parties.

## Published interfaces

- Curated analytical tables/views for authorized customer analytics.
- A governed lookup API for approved consumer applications, if justified by latency and security requirements.
- A minimized customer context view for Fraud and AML products; avoid exposing unnecessary personal attributes.

## Quality expectations

- Source identifiers are unique within their declared source namespace.
- Customer-to-account relationships have valid effective periods and referential integrity.
- Required profile attributes meet agreed completeness thresholds by country/customer type.
- Identity links carry match method, confidence, and review status; unresolved conflicts are visible.
- Changes are traceable to source, event time, ingestion time, and transformation version.
- Cross-source duplicates and survivorship overrides are measurable and reviewable.

## Security, privacy, and residency

Classify direct identifiers and KYC attributes as restricted personal data. Use tokenized party keys in general analytics; expose direct identifiers only to approved purposes and roles. Apply region-aware storage and access rules. Minimize data shared with downstream products. Define retention and erasure/legal-hold behavior with the Privacy and Records Management functions; do not invent statutory retention periods.

## Product measures

- Customer identity match precision/recall on a reviewed synthetic test set.
- Duplicate party rate and unresolved match rate.
- Mandatory profile completeness by region and customer type.
- Relationship referential-integrity rate.
- Customer profile freshness and API/table availability where applicable.
- Consumer adoption and reduction in repeated point-to-point customer joins.

## Draft service hypothesis

Priority customer profile changes visible within 15 minutes after receipt by the platform; daily reconciliation for critical source populations. This hypothesis must be validated in Stage 7 and against actual local test measurements.

## Failure behavior and support

If identity resolution is uncertain, preserve source-level records and mark the match for review rather than merging automatically. If an upstream source is delayed, publish completeness/freshness status and last-successful event time. Customer Data Owner resolves definition and quality disputes; technical owner resolves pipeline/platform incidents; privacy/security incidents follow the enterprise incident process.
