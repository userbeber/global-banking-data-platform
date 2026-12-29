# 08 — Baselines, Assumptions and Evidence Register

## 1. Evidence hierarchy

1. Authoritative bank source records and finance-controlled ledgers.
2. Controlled operational systems with documented definitions and lineage.
3. Reconciled management information approved by the relevant owner.
4. Time studies and sampled operational evidence with documented methodology.
5. Expert estimates, vendor estimates or scenario assumptions—clearly labelled and not represented as realised evidence.

## 2. Baseline protocol

- Define population, geography, product, channel, currency, event-time and measurement period.
- Confirm inclusion/exclusion rules and source completeness.
- Agree whether the metric is a count, rate, duration, value or quality ratio.
- Account for seasonality, exposure, mix and changes to policy or operations.
- Preserve a reproducible snapshot and query/model version.
- Obtain business owner sign-off and Finance approval for monetised baselines.

## 3. Initial assumptions register

| Assumption ID | Assumption | Why it exists | Validation owner | Required evidence | Status |
|---|---|---|---|---|---|
| ASM-01 | Business and operating baselines are not yet supplied for this fictional bank | Portfolio case has no real bank operating history | Relevant Benefit Owner | Source extracts and signed baseline | Open |
| ASM-02 | USD is the portfolio reporting currency for worked examples | Enables consistent illustration | Finance | Approved reporting currency and FX convention | Illustrative |
| ASM-03 | The global scale figures are architectural scenario targets | Demonstrates target-state scale | Architecture Board | Capacity model and production workload profile | Illustrative |
| ASM-04 | Product adoption ramps over time rather than reaching full usage at launch | Reflects onboarding and change needs | Product Owner | Consumer onboarding and usage telemetry | To validate |
| ASM-05 | Some benefits are shared across products | Products form a dependency network | CDO / Finance | Attribution and allocation rules | To validate |
| ASM-06 | AWS cost depends on actual selected services, region, workload and pricing date | No real AWS account or deployment exists yet | FinOps Owner | Dated estimator output and measured usage | Not priced |
| ASM-07 | Local synthetic workload cannot evidence production value | Laptop workload differs from bank operations | Engineering Lead | Test report and workload definition | Accepted constraint |

## 4. Assumption status

Use `Open`, `Illustrative`, `To validate`, `Validated`, `Rejected` or `Expired`. Every assumption used in an approved investment decision needs an owner and review date.

## 5. Evidence retention

Store evidence in approved controlled repositories. Do not place production customer data, payment details, credentials, confidential bank records or sensitive case information in this public GitHub portfolio. Use synthetic, anonymised or appropriately approved test data only.
