# 05 — Credit Risk Management KPI Catalog

## 1. Objective

Provide consistent portfolio monitoring across countries, legal entities, products, origination cohorts and currencies. All definitions must follow the bank's approved credit-risk and accounting policies and jurisdiction-specific requirements.

## 2. KPI catalog

| ID | KPI | Formula | Initial pilot objective / control | Owner | Cadence |
|---|---|---|---|---|---|
| KPI-CR-01 | Non-performing loan (NPL) ratio | Gross balance of loans classified as non-performing under the approved policy ÷ gross loan balance | Report against approved risk appetite; do not impose a universal target | Chief Credit Risk Officer | Monthly |
| KPI-CR-02 | 30+ days-past-due ratio | Gross exposure of eligible accounts 30+ days past due ÷ eligible gross exposure | Baseline by portfolio and origination cohort | Credit Portfolio Management | Daily / monthly |
| KPI-CR-03 | Early-warning coverage | Eligible exposures with a current, evaluated early-warning status ÷ eligible exposures | ≥ 98% in pilot portfolios | Credit Risk Data Product Owner | Daily |
| KPI-CR-04 | Credit decision turnaround time p95 | 95th percentile of decision timestamp − complete application timestamp | Set segmented target after baseline by product and complexity | Lending Operations | Weekly |
| KPI-CR-05 | Probability-of-default calibration error | Difference between observed default rate and predicted PD, calculated by approved cohort/band and horizon | Within model-risk-approved tolerance; validate by segment | Credit Model Owner | Monthly / quarterly |
| KPI-CR-06 | Limit utilization | Outstanding eligible exposure ÷ approved credit limit | Monitor against policy limits by borrower and connected group | Credit Risk | Daily |
| KPI-CR-07 | Expected credit loss coverage | Recognized eligible impairment allowance ÷ eligible non-performing exposure (where this ratio is meaningful under Finance policy) | Report with explicit accounting basis; no universal target | Finance / Credit Risk | Monthly |

## 3. Definition controls

- Specify the authoritative loan/account status, days-past-due calculation, materiality threshold, cure period and non-performing classification policy.
- Distinguish borrower, facility, account, collateral, connected counterparty group and legal entity exposures.
- Define whether balances are gross, net, drawn, undrawn or exposure at default. Do not mix these in a single denominator.
- State the accounting date and risk-data effective date. Late adjustments must be traceable.
- Convert currencies using the Finance-approved rate policy and retain original currency values.
- For probability of default, define model version, rating date, forecast horizon, default event, observation window, calibration population and treatment of censored observations.
- Monitor model performance and fairness by relevant permitted segments; access to protected or sensitive attributes must be controlled and justified.
- Avoid look-ahead leakage: features must be available at the time the decision or forecast would actually have been made.

## 4. Key dimensions

Country, legal entity, product, industry, borrower segment, origination vintage, collateral class, currency, facility type, rating/PD band, days-past-due bucket and model version.

## 5. Business decisions

Support portfolio appetite monitoring, early-warning intervention, collection prioritization, credit policy review, model monitoring and capital/risk reporting. Final credit policy and accounting interpretation remain with authorized bank functions.
