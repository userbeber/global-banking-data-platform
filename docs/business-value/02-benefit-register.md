# 02 — Enterprise Benefit Register

All targets and figures remain hypotheses until baselined and approved. A product owner is accountable for operational outcomes; Finance validates financial claims.

| Benefit ID | Goal / product | Benefit hypothesis | Measure / formula | Primary owner | Evidence | Classification | Status |
|---|---|---|---|---|---|---|---|
| BV-01 | BG-01 / DP-003 | Better prioritisation helps investigators focus on higher-value alerts | Confirmed-fraud yield = confirmed fraud cases / closed investigated alerts | Head of Fraud | Case management and loss records | Risk / productivity | Hypothesis |
| BV-02 | BG-01 / DP-004 | Consolidated context reduces time to assemble an AML case | Median analyst handling time = median active handling minutes per closed case | MLRO delegate | Case workflow timestamps and time study | Capacity released | Hypothesis |
| BV-03 | BG-01 / DP-002, DP-003 | Earlier payment risk context may reduce preventable payment fraud loss | Exposure-adjusted fraud loss rate = confirmed fraud loss / eligible payment value | Head of Fraud + Payments | Finance loss ledger and payment events | Loss reduced | Hypothesis |
| BV-04 | BG-02 / DP-001 | Better customer identity resolution reduces duplicate manual research | Duplicate-resolution effort per 1,000 customers | Customer Data Owner | MDM resolution logs and operations study | Productivity | Hypothesis |
| BV-05 | BG-02 / DP-001 | More complete customer context improves service decisions | Profile completeness = profiles meeting approved completeness rules / eligible profiles | Head of Customer | Data-quality results and service outcomes | Decision/customer | Hypothesis |
| BV-06 | BG-03 / DP-005 | Timelier exposure data improves portfolio monitoring | Exposure freshness = time from source event to approved risk view | CRO delegate | Risk marts and source timestamps | Risk/control | Hypothesis |
| BV-07 | BG-03 / DP-005 | Earlier risk signals improve review prioritisation | Early-warning review coverage = eligible flagged exposures reviewed within policy window / eligible flagged exposures | Credit Risk Owner | Risk workflow and case evidence | Risk/control | Hypothesis |
| BV-08 | BG-04 / DP-006 | Standardised finance data reduces manual reconciliation effort | Reconciliation hours per close cycle | Group Controller | Close records and time study | Capacity / cost avoidance | Hypothesis |
| BV-09 | BG-04 / DP-006, DP-007 | Reusable reconciled data shortens reporting preparation | Median business days from period close to approved report pack | Regulatory Reporting Owner | Close calendar and approval workflow | Productivity/control | Hypothesis |
| BV-10 | BG-05 / all products | Certified data products reduce repeated data discovery and definition work | Reuse rate = qualifying downstream consumers / eligible certified products | CDO delegate | Catalog access and consumer registry | Platform economics | Hypothesis |
| BV-11 | BG-06 / platform | Automated recovery and observability reduce service disruption | Business-impacting data-service downtime per period | Platform SRE Lead | Monitoring and incident records | Resilience | Hypothesis |
| BV-12 | BG-08 / platform | Shared standards and reusable components reduce duplicated build effort | Avoided duplicate delivery effort, evidenced by retired or not-started work | Data Platform Director | Portfolio, time records and architecture review | Cost avoidance | Hypothesis |
| BV-13 | BG-08 / platform | Workload scheduling and lifecycle policies lower unit cost | Cost per million successfully processed records, by workload class | FinOps Owner | Metering, usage and quality logs | Cash / cost efficiency | Hypothesis |

## Benefit-register controls

- Keep one canonical Benefit ID and one accountable owner.
- Record the baseline period, measurement window, source system and Finance approval reference before a claim becomes `Approved`.
- Record dependencies and confounding changes (policy, staffing, vendor, product mix, fraud strategy, seasonality).
- Separate gross value, realised value, forecast value and avoided cost.
- A benefit may be linked to several products, but the monetary amount is allocated once using an agreed attribution rule.

## Status vocabulary

`Hypothesis → Baseline in progress → Baseline approved → Target approved → In delivery → Realisation monitoring → Finance validated → Closed / Not achieved`
