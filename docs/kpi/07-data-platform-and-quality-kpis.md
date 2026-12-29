# 07 — Data Platform, Data Quality, Governance, Reliability and FinOps KPIs

## 1. Objective

Measure whether the platform reliably delivers trusted data products at an acceptable cost while meeting security, privacy, lineage and operational control requirements.

## 2. Platform reliability and delivery

| ID | KPI | Formula | Initial pilot objective / control | Owner | Cadence |
|---|---|---|---|---|---|
| KPI-DP-01 | Data product freshness attainment | Eligible publication cycles meeting the product freshness objective ÷ eligible publication cycles | ≥ 99% for designated critical local-pilot products | Data Product Owner | Daily |
| KPI-DP-02 | Pipeline success rate | Successful eligible pipeline runs ÷ all eligible pipeline runs | ≥ 99% after excluding only formally approved cancellations | Data Engineering Lead | Daily / weekly |
| KPI-DP-03 | End-to-end data latency p95 | p95 of governed event-to-serving delay for the defined workload | Set per product; streaming fraud pilot proposal ≤ 60 seconds from event to alert | Platform SRE | Near-real-time / daily |
| KPI-DP-04 | Data product availability | Eligible time intervals where the consumer-facing product meets its availability definition ÷ eligible intervals | Establish product-specific SLO; do not treat batch schedule gaps as continuous uptime | Platform SRE | Monthly |
| KPI-DP-05 | Recovery test success | Recovery exercises meeting approved RTO/RPO and integrity objectives ÷ exercises executed | 100% of scheduled critical-product exercises pass or have approved remediation | Platform Resilience Owner | Quarterly / semiannual |
| KPI-DP-06 | Change failure rate | Production-like releases causing rollback, hotfix or incident within the agreed window ÷ production-like releases | Establish baseline and improve without reducing test coverage | Engineering Lead | Monthly |

## 3. Data quality KPIs

| ID | KPI | Formula | Initial pilot objective / control | Owner | Cadence |
|---|---|---|---|---|---|
| KPI-DQ-01 | Critical rule pass rate | Critical data-quality rules passing ÷ critical rules executed | ≥ 99.5%; hard-stop rules have zero accepted failures | Domain Data Owner | Per run / daily |
| KPI-DQ-02 | Required-field completeness | Applicable required values present and valid ÷ applicable required values expected | ≥ 99% for pilot critical fields | Source/Data Owner | Per run |
| KPI-DQ-03 | Key uniqueness rate | Distinct valid business keys ÷ non-null business keys | 100% where uniqueness is a contract invariant | Data Product Owner | Per run |
| KPI-DQ-04 | Referential integrity rate | Child records with valid parent reference ÷ child records requiring a parent | 100% for critical relationship constraints or explicit quarantine | Data Model Owner | Per run |
| KPI-DQ-05 | Schema compatibility pass rate | Producer schema changes passing compatibility policy ÷ producer schema changes evaluated | 100% of changes must pass or use an approved breaking-change process | Data Contract Owner | On change |
| KPI-DQ-06 | Defect remediation within SLA | Critical data defects remediated within their approved severity SLA ÷ critical defects due | ≥ 95%; zero overdue severity-1 defects without approved exception | Data Quality Lead | Daily / monthly |

## 4. Governance, lineage, security and privacy

| ID | KPI | Formula | Initial pilot objective / control | Owner | Cadence |
|---|---|---|---|---|---|
| KPI-GV-01 | Critical data product ownership coverage | Critical products with approved business owner and technical owner ÷ critical products | 100% | Chief Data Office | Monthly |
| KPI-GV-02 | Critical lineage coverage | Critical fields/products with traceable source-to-consumer lineage ÷ critical fields/products in scope | 100% for pilot critical products | Data Governance Lead | Monthly |
| KPI-GV-03 | Sensitive-data classification coverage | In-scope sensitive fields with approved classification and handling rule ÷ sensitive fields identified | 100% | Data Protection / Security Owner | Monthly |
| KPI-GV-04 | Access review completion | Required access reviews completed by due date ÷ access reviews due | 100% for privileged and sensitive-data access reviews | IAM Owner | Quarterly |
| KPI-GV-05 | Regional policy control coverage | In-scope data flows with documented and tested residency/access policy ÷ in-scope flows | 100% before a flow is approved for release | Privacy / Legal / Data Owner | Per release / quarterly |
| KPI-GV-06 | Data subject request timeliness | Applicable requests completed within the relevant jurisdictional deadline ÷ applicable requests due | 100% of deadlines met; deadlines configured by Legal/Privacy | Privacy Operations | Monthly |

## 5. FinOps and capacity

| ID | KPI | Formula | Initial pilot objective / control | Owner | Cadence |
|---|---|---|---|---|---|
| KPI-FO-01 | Unit processing cost | Attributable compute + storage + orchestration cost ÷ agreed processed unit | Establish baseline by workload and environment | FinOps Owner | Monthly |
| KPI-FO-02 | Storage growth rate | (Current period stored bytes − prior period stored bytes) ÷ prior period stored bytes | Track by storage class, retention policy and data zone | Storage Owner | Monthly |
| KPI-FO-03 | Idle resource cost share | Cost of resources identified as idle ÷ total attributable infrastructure cost | Reduce from baseline; retain evidence of business justification for exceptions | Platform Owner | Weekly / monthly |
| KPI-FO-04 | Forecast variance | Absolute(actual cost − forecast cost) ÷ forecast cost | Initial proposal ≤ 15% after baseline stabilizes | FinOps Owner | Monthly |
| KPI-FO-05 | Capacity headroom | (Measured safe capacity − observed peak demand) ÷ measured safe capacity | Define per service and load test; alert before headroom reaches approved floor | Platform SRE | Daily / load test |

## 6. Important measurement rules

- A pipeline run can succeed technically while publishing incorrect data. Pair run success with data-quality and freshness KPIs.
- Define eligible schedule windows and approved maintenance windows before calculating availability.
- For freshness, calculate from source event/effective time to consumer availability, not simply from job start time.
- Define data-quality rule severity, scope and weighting. A count of passed rules must not allow many low-risk checks to hide one critical failure.
- A schema compatibility pass does not prove semantic compatibility. Contract review must consider field meaning, nullability, units, code sets and business rules.
- Unit cost requires an allocation method for shared resources and a stable denominator. Do not compare local emulation cost directly with future AWS bills.
- RTO/RPO values are set in Stage 07 with business impact analysis. This catalog measures whether approved objectives are met; it does not set them.
