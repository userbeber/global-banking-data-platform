# 09 — Alerting, Escalation and Service Ownership

## 1. Alert design

Alert on user-impacting symptoms and SLO burn, then use infrastructure metrics to diagnose. An alert must identify service, environment, affected region/product, SLI, measured value, threshold, start time, runbook, owner and severity.

## 2. Severity model (proposed)

| Severity | Example | Response expectation |
|---|---|---|
| SEV-1 | Tier 1 service unavailable, material data corruption, suspected unauthorized access, or critical reporting window at risk | Immediate incident command and security/risk escalation; 24x7 only where the approved support model provides it |
| SEV-2 | Major degradation, freshness breach or repeated failed critical batches affecting multiple consumers | Urgent owner engagement and documented mitigation |
| SEV-3 | Limited product degradation with workaround and no immediate critical deadline | Prioritized business-hours response |
| SEV-4 | Cosmetic issue, non-critical backlog or improvement request | Normal backlog/change process |

The response target is not the same as the restoration target. Define both in the approved support model.

## 3. Alert conditions

- Availability SLO burn rate exceeds approved threshold.
- Freshness exceeds product-specific warning/critical thresholds.
- Expected source partitions/offsets stop advancing.
- Batch misses its deadline or fails a critical quality gate.
- Reconciliation difference exceeds approved tolerance.
- Backup or restore verification fails.
- Data-quality status is unknown due to missing telemetry.
- Capacity forecast threatens service objective.

## 4. Escalation path

On-call/operations → Technical Service Owner → Data Product Owner → Business Service Owner. Include Security Incident Response for suspected compromise; Risk/Compliance and MLRO for relevant fraud/AML or reporting impact; executive incident sponsor for prolonged material disruption.

## 5. Communication

Initial notification must state known impact, affected products/regions, stale-data risk, workaround, next update time and incident channel. Do not promise a restoration time without evidence. Send recovery confirmation only after validation and owner acceptance.

## 6. Ownership matrix

Each service must have a named role/accountable team for: SLO, dashboard, alert routing, runbook, dependency register, backup policy, restore test, incident communications and monthly review. Vacant ownership is a readiness failure.
