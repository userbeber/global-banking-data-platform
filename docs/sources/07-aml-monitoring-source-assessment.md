# SRC-05 — Financial Crime Monitor

## Source identity

- **Source ID:** SRC-05
- **Fictional system:** Financial Crime Monitor (FCM)
- **Assessment status:** Assumed design profile; technical evidence to validate.
- **Business purpose:** Transaction-monitoring alerts, screening matches, risk indicators, cases, investigation actions, dispositions and reporting decisions.

## Data scope

AML alert, screening result, party match, case, case event and outcome.

## Data structures and semantics

Use case ID, alert ID, subject ID, rule/scenario version, event time and decision history. Keep allegations, alerts and confirmed findings distinct.

## Proposed integration

Proposed: highly restricted event/API feed and controlled case export. No broad unfiltered replication.

## Criticality and downstream consumers

- **Criticality:** Tier 1; highly restricted financial-crime data.
- **Data products:** DP-004 AML Intelligence; selected governed attributes to DP-003 Fraud Intelligence; DP-007 only through approved reporting extracts.

## Security, privacy and operational controls

Strict purpose limitation, least privilege, segregation of duties, audit logs and retention/legal-hold review. Do not expose suspicious-activity reports or confidential investigative material in public examples.

## Known assessment risks

Confidentiality constraints, restricted disclosure, case lifecycle complexity and sensitive narrative fields.

## Onboarding decision

Blocked unless MLRO/privacy/legal approvals define purpose, fields, users, retention and disclosure restrictions.

## Evidence still required

1. Named business owner, technical owner and data steward.
2. Approved data dictionary, schema and representative synthetic sample.
3. Read-only connectivity test and approved extraction identity.
4. Measured row counts, bytes, change rates, peak rates and historical retention.
5. Profiling output for completeness, validity, uniqueness, consistency and timeliness.
6. Security classification and privacy/purpose approval.
7. Source service window, maintenance, incident and recovery dependencies.
8. Written approval for the selected extraction and replay strategy.

**Evidence rule:** the source profile above is a design hypothesis for the fictional bank. Do not record an assumption as a verified source capability.
