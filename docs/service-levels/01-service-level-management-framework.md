# 01 — Service-Level Management Framework

## 1. Objective

Create one consistent method to define, measure, report and improve reliability for each data platform service and data product. Reliability must be expressed from the consumer's perspective, not merely by whether a process or container is running.

## 2. Terms

| Term | Meaning | Example |
|---|---|---|
| SLA | An approved agreement between a provider and its consumers, including scope, measurement, exclusions, responsibilities and remedies/escalation | Approved monthly availability commitment for a managed data product |
| SLO | A provider's target for an SLI over a stated measurement window | 99.9% successful service availability per calendar month |
| SLI | A quantitative measurement of a service outcome | Successful eligible requests / all eligible requests |
| Error budget | The permitted amount of unreliability implied by an SLO | 0.1% of eligible time for a 99.9% availability SLO |
| RTO | Maximum approved time to restore a service after a disruptive event | Restore service within 60 minutes |
| RPO | Maximum approved data-loss interval measured as time | Recover with no more than 15 minutes of committed data loss |
| MTD | Maximum Tolerable Downtime, determined by business impact analysis | Maximum period a business process can remain unavailable |

An SLO is an engineering target. An SLA is a governed commitment. Never label a proposed SLO as a contractual SLA without approval from the accountable business, technology, risk and legal stakeholders.

## 3. Management lifecycle

1. Identify the service and its consumers.
2. Classify business criticality and data sensitivity.
3. Map upstream, downstream and infrastructure dependencies.
4. Define user-centred SLIs with precise numerator, denominator, exclusions and source of truth.
5. Set SLO targets and measurement windows.
6. Perform a business impact analysis and approve RTO/RPO.
7. Implement instrumentation, dashboards and alerts.
8. Test the measurements and recovery procedures.
9. Review actual performance, error-budget consumption and incidents.
10. Revise targets through formal change control.

## 4. Governance and ownership

- Business Service Owner: accountable for business impact, tier and consumer expectations.
- Technical Service Owner: accountable for architecture, operational readiness and reliability improvement.
- Data Product Owner: accountable for product-specific freshness, completeness, usability and consumer communication.
- SRE/Platform Operations: defines instrumentation, alerting, incident response and error-budget reporting.
- Data Governance and Risk: reviews data correctness, privacy, retention and regulatory implications.
- Contract approver: approves an SLA before it becomes externally or internally binding.

## 5. Measurement rules

Every indicator must state: population, numerator, denominator, unit, time zone, aggregation window, late-arriving-data policy, maintenance policy, missing-telemetry policy, owner and dashboard/source of truth. Missing telemetry must not automatically be interpreted as success.

## 6. Scope boundary

The data platform provides decision-support and regulatory data services. Payment authorization and ledger posting remain in their authoritative operational systems. Any future move into a real-time decisioning path requires a separate criticality assessment and architecture review.
