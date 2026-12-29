# 05 — DP-003 Fraud Detection Intelligence Product Specification

## Product identity

- **Product ID:** DP-003
- **Name:** Fraud Detection Intelligence
- **Domain:** Financial Crime / Fraud
- **Status:** Defined; implementation pending
- **Proposed criticality:** Tier 0
- **Business owner role:** Global Head of Fraud
- **Data owner role:** Fraud Data Owner
- **Steward role:** Fraud Data Steward
- **Technical owner role:** Fraud Data Product Owner / Fraud Analytics Engineering Lead

## Purpose and consumers

Provide governed transaction-risk features, fraud scores, reason codes, alerts, and investigator feedback to support timely fraud-risk decisions and measurable fraud operations. The product supports decision-making; it does not independently prove criminal conduct or replace authorized investigator judgment.

## Consumer decisions

- Prioritize payment or account activity for review.
- Apply approved step-up, hold, decline, or release policies through authorized operational systems.
- Investigate patterns across customer, device, account, payment, and counterparty relationships.
- Measure alert precision, recall where labels support it, false-positive burden, and detection latency.
- Monitor drift, feature freshness, and rule/model performance.

## Inputs and upstream dependencies

- DP-002 Global Payment Intelligence: normalized payment events and lifecycle context.
- DP-001 Global Customer 360: minimized party relationship and approved risk context.
- Fraud case management system: alerts, investigator dispositions, confirmed outcomes, and timestamps.
- Device/channel telemetry and account activity where simulated and authorized.
- Approved reference and risk signals, with provider provenance and effective dates.
- Versioned fraud rules/models and feature definitions.

## Output entities and grain

- **Fraud Feature Snapshot:** one entity/payment/account and feature event time, with feature-set version.
- **Fraud Risk Assessment:** one assessment per subject/event/model-or-rule version/time.
- **Fraud Alert:** one alert instance with severity, reason codes, creation time, and status.
- **Fraud Disposition:** one investigator outcome event linked to an alert, with reviewer role and outcome time.
- **Model/Rule Performance Snapshot:** one model/rule version, cohort, and evaluation window.

Do not overwrite prior assessments or investigator outcomes. Preserve the version and time context used for each decision.

## Published interfaces

- Risk score/alert event for authorized near-real-time consumers.
- Curated alert and disposition history for fraud operations analytics.
- Versioned feature datasets for reproducible model training and evaluation.
- Restricted investigator context view with purpose-based access.

## Quality and model-risk expectations

- Each score/alert links to input event IDs, feature-set version, model/rule version, and scoring time.
- Features meet freshness, null, range, and semantic checks before scoring.
- Late-arriving data and missing features are explicitly represented; do not silently substitute misleading zero values.
- Labels distinguish confirmed fraud, suspected fraud, legitimate, unresolved, and other approved outcomes.
- Evaluation avoids leakage and uses time-aware train/test splits.
- Precision/recall reports disclose label maturity, cohort, class imbalance, and observation window.
- Model changes require documented validation, approval, rollback plan, and monitoring as defined by model-risk governance.

## Security and privacy

Fraud indicators, customer links, and investigator notes are restricted. Apply least privilege, row/attribute restrictions, audit logs, retention and masking controls. Do not share investigator notes with general analytics consumers. Never use real customer details in the portfolio.

## Product measures

- Alert precision among alerts with final disposition.
- Fraud loss rate/amount using an explicitly defined exposure and confirmed-loss population.
- Detection latency from accepted payment event to alert publication.
- False-positive review volume and investigator workload.
- Feature freshness and missing-feature rate.
- Model/rule drift and outcome coverage.

## Draft service hypothesis

For the defined local test workload, produce a score/alert event within five seconds after an accepted input event. The actual measured latency, percentile, event volume, and failure conditions must be recorded in engineering tests; the five-second figure is not an approved production SLO.

## Failure behavior and support

If a required feature is unavailable, use an explicitly approved fallback or fail-safe path; never silently emit an apparently valid score from incomplete inputs. Route model/data-quality incidents to Fraud technical owner and Model Risk. Fraud business owner owns alert policy and investigator outcomes; only authorized operational systems may execute customer-impacting actions.
