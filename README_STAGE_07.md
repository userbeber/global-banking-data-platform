# Stage 7 — Service Levels, Reliability and Recovery

## Purpose

This stage defines measurable reliability expectations for the Global Banking Group enterprise data platform. It establishes Service Level Agreements (SLAs), Service Level Objectives (SLOs), Service Level Indicators (SLIs), error budgets, Recovery Time Objectives (RTOs), and Recovery Point Objectives (RPOs).

## Scope

The platform supports analytics, fraud/AML intelligence, customer data products, credit risk, financial consolidation and regulatory reporting. It is **not** the bank's payment authorization or core-ledger execution path. A platform outage must not be represented as stopping or authorizing a customer payment.

## Important status of targets

All targets in this stage are proposed engineering baselines for the fictional bank. They are not legal requirements, regulatory limits, existing contractual commitments, or demonstrated production results. A real service owner must approve each target after dependency, cost, risk and recovery testing.

## Contents

- `docs/service-levels/01-service-level-management-framework.md`
- `docs/service-levels/02-service-catalog-and-criticality-tiers.md`
- `docs/service-levels/03-sli-definitions-and-measurement.md`
- `docs/service-levels/04-slo-and-sla-catalog.md`
- `docs/service-levels/05-availability-and-error-budget-model.md`
- `docs/service-levels/06-batch-streaming-and-data-freshness-objectives.md`
- `docs/service-levels/07-rto-rpo-and-recovery-tiers.md`
- `docs/service-levels/08-disaster-recovery-strategy.md`
- `docs/service-levels/09-alerting-escalation-and-service-ownership.md`
- `docs/service-levels/10-error-budget-policy-and-reliability-prioritization.md`
- `docs/service-levels/11-dependency-and-resilience-engineering.md`
- `docs/service-levels/12-reliability-test-and-evidence-plan.md`
- `docs/service-levels/13-service-reporting-and-continuous-review.md`
- `docs/service-levels/README.md`
- `docs/adr/0008-service-tiering-and-recovery-objectives.md`
- `docs/roadmap/stage-07-acceptance-criteria.md`

## Installation

From the repository root, copy the ZIP's `docs/` contents into the existing `docs/` directory and copy this file to the repository root. Then stage the listed files, run `git diff --cached --check`, review the diff, and only then commit.

## Local demonstration boundary

The local WSL2 implementation can demonstrate SLI calculations, freshness measurement, error-budget calculations, backup/restore workflows and recovery runbooks. A single laptop and a single local Docker environment cannot prove multi-AZ or multi-region availability. Do not claim production RTO/RPO achievement unless a timed recovery test produces evidence.
