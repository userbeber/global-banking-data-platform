# 03 — Fraud Detection and AML KPI Catalog

## 1. Flagship use-case outcomes

The flagship objective is to identify and prioritize suspicious payment activity quickly and consistently while controlling customer friction, investigator workload, financial loss, privacy exposure and false positives. A risk score is an investigation aid, not a determination of guilt.

All metrics below require documented adjudication and monitoring. Proposed values are pilot hypotheses, not universal industry benchmarks or regulatory requirements.

## 2. Fraud detection KPIs

| ID | KPI | Formula | Initial pilot objective / control | Owner | Cadence |
|---|---|---|---|---|---|
| KPI-FR-01 | Alert precision | Confirmed-fraud alerts with final disposition ÷ all investigated alerts with final disposition | Baseline by segment; proposed pilot ≥ 30% | Fraud Operations | Weekly |
| KPI-FR-02 | Confirmed fraud recall | Confirmed fraud cases detected by the system within the agreed detection window ÷ all confirmed fraud cases in the matured evaluation cohort | Baseline first; proposed pilot ≥ 80% on a clearly labelled back-test cohort | Fraud Analytics / Model Owner | Monthly |
| KPI-FR-03 | False-positive alert share | Legitimate alerts with final legitimate disposition ÷ investigated alerts with final disposition | Reduce from baseline without breaching recall or risk appetite | Fraud Operations | Weekly |
| KPI-FR-04 | Event-to-alert latency p95 | 95th percentile of (alert-created timestamp − payment-event timestamp) | Proposed p95 ≤ 60 seconds for the streaming pilot; measured on event-time-valid records | Streaming Platform Owner | Every 5 minutes / daily |
| KPI-FR-05 | Fraud loss rate | Confirmed fraud loss net of recoveries ÷ eligible settled payment value × 10,000 | Baseline by payment rail, country, channel and currency | Group Fraud Director | Monthly |
| KPI-FR-06 | High-risk transaction decision coverage | Eligible high-risk payments with a recorded decision and policy/rule version ÷ eligible high-risk payments | 100% decision traceability in the pilot | Payment Risk Product Owner | Daily |
| KPI-FR-07 | Fraud case evidence completeness | Cases containing all mandatory evidence fields ÷ cases sampled or closed | ≥ 99% for mandatory fields in pilot | Fraud Case Management Owner | Weekly |

## 3. AML operations KPIs

| ID | KPI | Formula | Initial pilot objective / control | Owner | Cadence |
|---|---|---|---|---|---|
| KPI-AML-01 | Alert triage within SLA | Alerts triaged within the approved operational deadline ÷ alerts due for triage | ≥ 95% against a deadline approved by Compliance | AML Operations Lead | Daily |
| KPI-AML-02 | Investigation ageing | Median and p95 elapsed time from case creation to disposition, shown by case type and priority | Baseline, then reduce aged backlog without lowering investigation quality | AML Investigations Lead | Daily / weekly |
| KPI-AML-03 | Escalation rate | Alerts escalated to formal investigation ÷ alerts triaged | Baseline by scenario and region; investigate unexpected shifts | AML Operations Lead | Weekly |
| KPI-AML-04 | Filing timeliness | Reports submitted within the applicable jurisdiction-specific deadline ÷ reports required and due | 100% of required filings on time; deadline configuration owned by Compliance | MLRO / Compliance | Per filing / monthly |
| KPI-AML-05 | Case rework rate | Closed cases reopened or returned for missing/insufficient evidence ÷ closed cases | Reduce from baseline; preserve required review quality | AML Quality Assurance | Monthly |
| KPI-AML-06 | Watchlist screening outcome traceability | In-scope screening decisions with source-list version, rule version and decision evidence ÷ in-scope decisions | 100% traceability | Sanctions Screening Owner | Daily |

## 4. Essential denominator and label controls

- Precision denominator includes only investigated alerts with final disposition. Report unresolved and pending shares separately.
- Recall denominator is all confirmed fraud in a matured, explicitly bounded cohort; it is difficult to know the full universe of fraud. Document discovery channels and residual label bias.
- Do not call an uninvestigated alert a false positive.
- Define alert-to-case deduplication, case reopening, split/merged cases, confirmed-fraud evidence and loss-recognition policy.
- For machine learning, freeze the evaluation cohort and avoid using future information that would not have been available at scoring time.
- Report confidence intervals or sample sizes where appropriate. A result on a very small sample must not be presented as stable.
- Keep fraud and AML outcomes separate. A suspicious-activity alert does not prove a predicate offence or criminal intent.

## 5. Key dimensions

Subject to authorization and applicable data minimization: region, booking legal entity, payment rail, channel, transaction type, customer segment, merchant category, currency, rule/model version, alert priority, investigation team, outcome and event-time cohort.

## 6. Operational decisions supported

- Precision and workload: rule tuning, prioritization and investigator capacity planning.
- Recall and loss: control effectiveness and risk appetite assessment.
- Event-to-alert latency: streaming capacity and payment-risk service SLOs.
- Alert ageing and filing timeliness: staffing, queue management and compliance escalation.
- Evidence completeness and traceability: auditability and control assurance.
