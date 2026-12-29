# SRC-04 — Fraud Decision Engine

## Source identity

- **Source ID:** SRC-04
- **Fictional system:** Fraud Decision Engine (FDE)
- **Assessment status:** Assumed design profile; technical evidence to validate.
- **Business purpose:** Fraud scores, rules, alerts, model/rule versions, decision reasons, investigator disposition and confirmed outcomes.

## Data scope

Transaction risk assessment, score, alert, rule hit, disposition, model metadata.

## Data structures and semantics

Every score must identify model/rule version, feature timestamp, decision timestamp and transaction correlation ID. Separate alert creation from confirmed fraud outcomes.

## Proposed integration

Proposed: event stream for score/alert events; controlled case export for dispositions and labels.

## Criticality and downstream consumers

- **Criticality:** Tier 1; supports fraud prevention and feedback loops.
- **Data products:** DP-003 Fraud Intelligence; DP-004 AML Intelligence; DP-002 Payment Intelligence.

## Security, privacy and operational controls

Restricted investigative data; prevent leakage of future labels into model features; preserve score and model version; access must be need-to-know.

## Known assessment risks

Label delay, label leakage, model drift, rule changes and alert-to-case many-to-many relationships.

## Onboarding decision

Blocked until model-risk, investigation access, event semantics and label governance are signed off.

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
