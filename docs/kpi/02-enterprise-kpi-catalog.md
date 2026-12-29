# 02 — Enterprise KPI Catalog

## 1. Executive scorecard

The following values are **proposed pilot objectives**, not bank-wide commitments or regulatory thresholds. Baseline and approval are required before adoption.

| ID | KPI | Formula / calculation | Initial pilot objective | Owner | Review |
|---|---|---|---|---|---|
| KPI-EX-01 | Net confirmed fraud loss rate | Confirmed fraud loss, net of recoveries, in reporting currency ÷ eligible settled payment value × 10,000 (bps) | Establish baseline, then reduce by an owner-approved percentage without degrading legitimate-payment outcomes | Group Fraud Director | Monthly |
| KPI-EX-02 | Fraud alert precision | Investigated alerts adjudicated as confirmed fraud ÷ investigated alerts with final disposition | ≥ 30% for a pilot segment after label maturity; validate against workload and risk appetite | Fraud Operations | Weekly |
| KPI-EX-03 | Customer golden-record coverage | In-scope active customers linked to an approved golden record ÷ in-scope active customers | ≥ 98% in selected pilot markets | Chief Data Office / Customer Data Owner | Monthly |
| KPI-EX-04 | Credit portfolio NPL ratio | Gross non-performing loan balance ÷ gross loan balance | Report by portfolio and compare to approved risk appetite; no universal target imposed by this project | Chief Credit Risk Officer | Monthly |
| KPI-EX-05 | Finance reconciliation completion | Reconciliation groups completed and signed off by close deadline ÷ groups due | ≥ 99% by agreed close calendar in pilot | Group Financial Controller | Daily during close; monthly summary |
| KPI-EX-06 | Critical data product freshness attainment | Successful publication cycles meeting freshness objective ÷ eligible scheduled cycles | ≥ 99% for designated critical products | Data Platform Owner | Daily / monthly |
| KPI-EX-07 | Critical data quality pass rate | Critical quality checks passed ÷ critical quality checks executed | ≥ 99.5%, with zero tolerance for designated hard-stop controls | Domain Data Owners | Daily |
| KPI-EX-08 | Data access review completion | Required privileged-access reviews completed on time ÷ reviews due | 100% for in-scope privileged roles | CISO delegate / Data Security Owner | Quarterly |
| KPI-EX-09 | Reporting currency conversion coverage | Eligible financial records with approved FX conversion ÷ eligible financial records requiring conversion | 100% before financial publication | Finance Data Owner | Each reporting run |
| KPI-EX-10 | Unit data processing cost | Attributable compute + storage + orchestration cost ÷ agreed unit (e.g., million processed events) | Establish baseline, then reduce cost per unit without breaching SLOs or quality controls | FinOps Owner | Monthly |

## 2. KPI definition notes

### KPI-EX-01 — Net confirmed fraud loss rate

- Grain: settled payment transaction, aggregated by the agreed loss-recognition period.
- Denominator: eligible settled payment value; define treatment of reversals, refunds, chargebacks, intercompany transfers and test transactions.
- Numerator: confirmed fraud loss less recognized recoveries under the Finance-approved policy.
- Currency: normalize using the approved finance rate policy; never add raw amounts in different currencies.
- Limitation: losses may be recognized later than transaction initiation. Publish the cohort and maturity window.

### KPI-EX-02 — Fraud alert precision

- Grain: alert, not transaction. A single transaction may create more than one alert only if deduplicated by the approved alert identity rule.
- Numerator: alerts with final adjudication of confirmed fraud.
- Denominator: alerts with a final disposition in the evaluation cohort. Exclude unresolved alerts from precision; report unresolved share separately.
- Limitation: precision changes with rules, thresholds, investigator practice and label maturity.

### KPI-EX-03 — Customer golden-record coverage

- Grain: in-scope active customer identity, defined at the bank's party/customer level.
- A customer linked to multiple legitimate roles or accounts remains one party; joint-account holders must not be incorrectly merged.
- Report match confidence and manual-review rates separately. A high coverage rate must not conceal false merges.

### KPI-EX-04 — Credit portfolio NPL ratio

- Use the institution's approved non-performing definition and reporting policy for the relevant jurisdiction and product.
- Calculate at a consistent accounting date and report gross balance basis.
- Break down by legal entity, country, product, currency, origination cohort, industry and risk segment where permitted.
- This project does not set a universal safe NPL ratio.

### KPI-EX-05 — Finance reconciliation completion

- Grain: reconciliation group or control account, based on the finance-owned reconciliation catalog.
- A group counts as complete only when required source balances tie, exceptions are dispositioned within policy, and required sign-off is recorded.
- Separately report unmatched amount, aged breaks and manual adjustments; completion alone is not evidence that values are correct.

## 3. Enterprise scorecard operating rules

- Every scorecard must display value, target, prior-period comparison, numerator/denominator, freshness timestamp and quality status.
- Show region and legal entity only where the viewer is authorized and the population is statistically meaningful.
- Red/amber/green statuses must be derived from approved thresholds, not manually selected by report authors.
- A breached KPI must have an owner, investigation ticket or recorded rationale, due date and action plan.
- Do not aggregate regional risk metrics into a group result if the group weighting method masks high-risk entities. Show both the weighted total and material outliers.
