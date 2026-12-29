# 10 — Machine Learning and AI Architecture

## 1. Use cases

- Fraud risk scoring and alert prioritization.
- AML anomaly and scenario support.
- Credit risk feature and portfolio analysis.
- Customer segmentation or service propensity only where purpose and fairness approvals exist.

## 2. Logical ML lifecycle

```mermaid
flowchart LR
  DATA[Governed Gold data] --> FEAT[Point-in-time feature datasets]
  FEAT --> TRAIN[Training and validation]
  TRAIN --> REG[Model registry and approval]
  REG --> DEP[Controlled deployment]
  DEP --> INF[Batch or online inference]
  INF --> MON[Drift, performance and fairness monitoring]
  MON --> REVIEW[Human review / retraining decision]
  REVIEW --> TRAIN
```

## 3. Data and feature requirements

- Preserve event and label timestamps; avoid future leakage.
- Build point-in-time-correct training sets.
- Track source snapshot, transformation version, feature definition and label provenance.
- Separate training, validation and test cohorts appropriately.
- Record missingness, drift, sampling bias, class imbalance and label delay.
- Restrict direct identifiers and sensitive attributes unless a documented lawful purpose and approval exists.

## 4. Model governance

A risk model owner, business approver, independent validation function and deployment operator must be named. Record intended use, prohibited use, model version, training data lineage, metrics, limitations, explainability approach, human override, monitoring thresholds and rollback path.

## 5. Human decision boundary

The portfolio demonstrates decision-support patterns. A risk score is not a final fraud finding, AML determination, credit decision or regulatory conclusion. High-impact actions require approved workflows, human accountability and legally reviewed policy.

## 6. AWS target and local profile

AWS target: Amazon SageMaker for managed experiments, training, registry and controlled endpoints where justified. Local profile: Python/scikit-learn and optional MLflow, using synthetic data and small models. Local results are pedagogical only and not validated operational models.

## 7. Model monitoring

Monitor data drift, feature freshness, prediction distribution, model performance when labels mature, calibration, alert volume, investigator feedback, disparate impact/fairness indicators where applicable, latency, failure rate and cost. Delayed fraud/AML labels require careful maturity windows.
