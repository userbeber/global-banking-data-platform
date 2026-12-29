# 05 — Data Platform Total Cost of Ownership (TCO)

## 1. Principle

The investment case must include the complete lifecycle cost of building, operating, changing, securing, recovering and eventually retiring the platform. Cloud compute is only one cost category.

## 2. Cost categories

| Cost category | Examples | Cost behaviour |
|---|---|---|
| Initial build | Engineering, architecture, migration, integration, data modelling | Mainly one-time / capital treatment subject to Finance policy |
| Cloud infrastructure | Object storage, compute, network egress, managed services, logs, backup | Usage-based / recurring |
| Open-source operations | Hosting, upgrades, compatibility, support, vulnerability remediation | People and infrastructure |
| Commercial software | Licences, support subscriptions, specialist tooling | Recurring / usage-based |
| Security and controls | IAM, secrets, encryption, scanning, audit, privacy engineering | Build and recurring |
| Reliability | Monitoring, on-call, incident response, resilience and DR exercises | Recurring |
| Data operations | Source support, reconciliation, data stewardship, issue resolution | Recurring |
| Change and adoption | Training, process change, user support, product onboarding | Per rollout / recurring |
| Governance and assurance | Model risk, privacy, compliance review, internal/external audit | Recurring / periodic |
| Exit and retirement | Data export, archival, deletion evidence, contract exit, migration | End-of-life / contingent |

## 3. TCO formula

`TCO(period) = build cost + migration cost + infrastructure cost + software/licence cost + people/operations cost + security/control cost + adoption/change cost + resilience/DR cost + exit cost − approved residual value`

Show costs by year and by product/workload. Separate one-off and recurring costs. Avoid counting shared platform costs in full against every data product; allocate them using a published driver such as compute usage, storage, consumer count or engineering capacity.

## 4. Unit economics

Possible operational unit costs:

- Cost per million valid records ingested.
- Cost per million transactions processed.
- Cost per successful pipeline run.
- Cost per TB-month stored, by storage tier and retention class.
- Cost per served query or analytical workload where metering is available.
- Cost per certified data product consumer.

A unit-cost improvement is valid only when the numerator and denominator use consistent scope, quality and service levels. A lower cost caused by dropped records, weaker quality, shorter retention contrary to policy or reduced control coverage is not an efficiency gain.

## 5. Local portfolio environment

The local WSL2/Docker environment is for reproducible development and demonstrable engineering behaviour. Its costs include laptop electricity, developer time and storage, but it is not a production AWS cost proxy. Local Docker resource usage cannot be extrapolated linearly to 100 million transactions/day.

## 6. AWS deployment estimate template

When an AWS account becomes available, estimate each service by region and environment using current AWS pricing tools and actual architecture choices. Include S3 storage and requests, Glue/Athena/EMR or selected compute, orchestration, data transfer, CloudWatch logs/metrics, KMS, secrets, backup, networking, NAT gateways/endpoints, and any commercial support. Validate pricing on the date of the estimate; do not hard-code a timeless price.

## 7. FinOps controls

- Environment-level budget and alert thresholds.
- Resource tags: application, domain, product, environment, owner, cost-centre and data-classification.
- Automated shutdown for non-production workloads where safe.
- Storage lifecycle and retention policies approved by Records/Legal.
- Query and compute budgets, partitioning and right-sizing.
- Egress and cross-region transfer review.
- Forecast-versus-actual monthly review.
- Owner for every material unallocated cost.
