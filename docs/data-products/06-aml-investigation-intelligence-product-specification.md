# 06 — DP-004 AML Investigation Intelligence Product Specification

## Product identity

- **Product ID:** DP-004
- **Name:** AML Investigation Intelligence
- **Domain:** Financial Crime / AML
- **Status:** Defined; implementation pending
- **Proposed criticality:** Tier 0
- **Business owner role:** Money Laundering Reporting Officer (MLRO)
- **Data owner role:** AML Data Owner
- **Steward role:** AML Data Steward
- **Technical owner role:** AML Data Product Owner / Compliance Data Engineering Lead

## Purpose and consumers

Provide restricted, explainable intelligence to support transaction-monitoring review, sanctions/PEP screening context, alert triage, entity relationships, investigation case management, and authorized reporting workflows. The product assists AML professionals; it does not make legal determinations or automatically decide whether a suspicious activity report must be filed.

## Consumer decisions

- Prioritize monitoring alerts for investigator review.
- See the transaction, customer, counterparty, and screening context used to create a signal.
- Link related alerts and cases with explainable relationships.
- Track investigation status, rationale, evidence references, and authorized disposition.
- Produce traceable, approved case information for authorized compliance/reporting functions.

## Inputs and upstream dependencies

- DP-002 Global Payment Intelligence: payment lifecycle, parties, corridor, amount, and timing.
- DP-001 Global Customer 360: minimized, authorized customer and KYC context.
- Approved sanctions, PEP, adverse-media, or other screening provider results where simulated; each result needs source, timestamp, match attributes, and review status.
- AML monitoring rules/typologies and version history.
- AML case management: case events, investigator actions, evidence references, and disposition.
- Reference data for country, legal entity, currency, customer type, and approved risk classifications.

## Output entities and grain

- **AML Monitoring Signal:** one rule/typology signal per subject/payment/window/version.
- **Screening Match:** one candidate match per screened party/provider dataset/version/time.
- **AML Alert:** one reviewable alert instance with rationale and source references.
- **Investigation Case:** one case with a stable case ID, status history, assigned role, and access classification.
- **Case Event:** one immutable event per investigator/system action.
- **Case Evidence Reference:** one reference to a governed source record or document; avoid duplicating restricted source content unnecessarily.

## Published interfaces

- Restricted case-management API or curated case dataset for authorized investigators.
- Controlled alert and monitoring views for compliance operations.
- Minimized aggregated AML metrics for approved management reporting.
- Immutable evidence and lineage references for auditability.

## Quality expectations

- Every alert has an explainable rule/typology version, event window, and source references.
- Screening matches preserve provider result, match rationale, review status, and timestamp.
- Case transitions follow an allowed workflow; actor role and event time are recorded.
- Alert-to-case linking is traceable, and duplicate/correlated alerts are handled by documented policy.
- Data gaps, late data, and unresolved matches are explicit.
- Case closure does not erase underlying history or evidence references.

## Security, privacy, and confidentiality

Treat case details, investigative rationale, suspicious activity indicators, and reporting status as highly restricted. Use strict role-based and attribute-based access, segregation of duties, access logging, purpose limitation, masking in non-production, and regional restrictions. Do not expose case narratives or reporting status in broad BI views. Do not store actual suspicious-activity reports or real case data in this educational repository.

## Product measures

- Monitoring signal-to-alert and alert-to-case traceability.
- Case completeness and required-evidence-reference rate.
- Time from alert creation to triage and case assignment.
- Case aging by approved category and jurisdiction.
- Screening match review turnaround and unresolved-match backlog.
- Unauthorized access attempts and privileged-access review completion.

## Draft service hypothesis

Monitoring signals become available within five minutes after all required upstream data is available; case status events are published within one minute. These are proposed engineering targets only and must be reviewed against the real operating model and Stage 7 requirements.

## Failure behavior and support

If source data or screening results are incomplete, mark the case context as incomplete and prevent the interface from implying a complete review pack. Preserve event history and audit evidence. The MLRO/AML business owner controls policy and case workflow; the AML technical owner resolves data-product issues; privacy/security incidents follow the controlled incident process.
