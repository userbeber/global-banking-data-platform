# 04 — Global Customer 360 KPI Catalog

## 1. Objective

Measure whether the bank can create a reliable, explainable and policy-compliant customer view across countries, legal entities, products and channels without incorrectly merging people or exposing data to unauthorized regions or users.

## 2. KPI catalog

| ID | KPI | Formula | Initial pilot objective / control | Owner | Cadence |
|---|---|---|---|---|---|
| KPI-C360-01 | Golden-record coverage | In-scope active customer parties linked to an approved golden record ÷ in-scope active customer parties | ≥ 98% in selected pilot markets, after false-merge controls pass | Customer Data Owner | Monthly |
| KPI-C360-02 | Duplicate party rate | Confirmed duplicate active party records ÷ active party records | Establish baseline; reduce safely without false merges | Master Data Management Owner | Monthly |
| KPI-C360-03 | False-merge rate | Audited incorrect entity merges ÷ audited merges | Zero tolerance for known material false merges; investigate every case | Customer Data Steward | Monthly |
| KPI-C360-04 | Mandatory attribute completeness | Present and valid mandatory attributes ÷ mandatory attributes required for applicable customer records | ≥ 99% for required fields, segmented by jurisdiction and customer type | Customer Data Owner | Daily / monthly |
| KPI-C360-05 | Profile freshness attainment | Profiles updated within the domain-approved freshness objective ÷ profiles requiring update | ≥ 99% for designated critical profile attributes | Customer Data Product Owner | Hourly / daily |
| KPI-C360-06 | Identity resolution review rate | Candidate matches sent for human review ÷ candidate matches scored | Establish safe operating baseline; monitor by source and country | Identity Resolution Owner | Weekly |
| KPI-C360-07 | Profile lineage coverage | Published critical profile attributes with source and transformation lineage ÷ critical profile attributes | 100% for critical attributes in the pilot | Data Governance Owner | Monthly |

## 3. Definitions and controls

- Define customer/party identity separately from account ownership, beneficial ownership, household, organization, joint account and authorized signatory relationships.
- A person can have multiple valid identifiers across jurisdictions. Do not treat identifier variation alone as proof of a duplicate.
- Measure false merges through independently reviewed samples and confirmed incidents; do not use only match-engine self-reported confidence.
- Completeness must be conditional: a field may be mandatory for one customer type or country and not applicable for another. The denominator must use the applicability rules in the data contract.
- Freshness uses the event or source-effective timestamp agreed for each attribute, not just the time a pipeline ran.
- Consent, lawful basis, retention, purpose limitation, data minimization and regional access must be enforced independently of data quality scores.

## 4. Key dimensions

Country/market, legal entity, customer type, source system, product relationship, attribute group, match method and confidence band, onboarding channel, data residency zone and update event type. Restrict sensitive dimensions to authorized roles.

## 5. Business decisions

Use these KPIs to prioritize source remediation, master-data rules, manual-review staffing, CRM/service adoption and data-product release gates. Do not optimize golden-record coverage at the expense of identity correctness or privacy controls.
