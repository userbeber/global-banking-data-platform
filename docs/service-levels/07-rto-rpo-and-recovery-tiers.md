# 07 — RTO, RPO and Recovery Tiers

## 1. Definitions

- **RTO:** maximum elapsed time from incident/recovery declaration to restoration of the agreed service level.
- **RPO:** maximum acceptable time interval between the incident point and the latest recoverable committed data state.
- **MTD:** maximum tolerable business disruption; it must be established by business impact analysis and should be greater than or equal to the approved RTO plus any required validation/resumption time.

RTO does not mean “time until a VM starts”. It ends when the service is validated and usable by its consumers. RPO is measured from recoverable business data, not merely the most recent backup file timestamp.

## 2. Proposed recovery objectives

| Service / tier | Proposed RTO | Proposed RPO | Key caveat |
|---|---:|---:|---|
| Tier 1 fraud/AML intelligence | 1 hour | 15 minutes | Requires durable event retention, replay, tested restore and redundant production dependencies |
| Tier 1 shared platform services | 1 hour | 15 minutes | Must be validated per dependency; identity/catalog/orchestration may have different recovery paths |
| Regulatory reporting during critical window | 4 hours | 1 hour | Immutable certified snapshots and controlled restatement process required |
| Tier 2 payment intelligence | 4 hours | 1 hour | Payment execution remains in operational systems |
| Tier 2 Customer 360 and Credit Risk | 8 hours | 4 hours | Rebuild from authoritative sources may be acceptable if source retention supports it |
| Tier 2 financial consolidation | 8 hours | 4 hours | Close calendar and ledger control totals may require a tighter window |
| Tier 3 development/experimentation | 2 business days | 24 hours | Rebuild may be preferred over expensive high availability |

These are design proposals, not proven capabilities. Business owners must approve RTO/RPO based on impact analysis, legal obligations, source replay capability and cost.

## 3. RTO clock

Start: time the authorized incident commander declares recovery invocation (retain incident detection time separately). End: time the service passes technical checks, data controls, security checks and consumer acceptance criteria, and the business owner authorizes return to service.

## 4. RPO verification

Record the last committed event/transaction sequence recoverable after restore. Compare to the incident point. Verify both time gap and record/control totals. If sources support replay, document offsets and retention limits. A backup created every 15 minutes does not by itself prove a 15-minute RPO.

## 5. Dependency feasibility

The effective service RTO is constrained by the slowest critical dependency and validation step. A product cannot claim a 1-hour RTO if identity, network, metadata, encryption keys or required source data take longer to restore.
