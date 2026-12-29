# 03 — Enterprise Data Platform RACI Matrix

## 1. How to read the matrix

- **R — Responsible:** performs the work.
- **A — Accountable:** owns the outcome and final decision for the activity.
- **C — Consulted:** provides input before the decision or completion.
- **I — Informed:** receives relevant status or outcome.

Each row has exactly one **A**. A role can be both accountable and responsible where the organization is small, but separation of duties should be considered for material controls. RACI does not override law, regulation, formal delegations, or committee charters.

## 2. Role abbreviations

| Code | Role |
|---|---|
| ES | Executive Sponsor |
| CDO | Chief Data Officer / Data Office |
| EA | Enterprise / Data Architect |
| BO | Business Owner / Domain Executive |
| DO | Domain Data Owner |
| DPO | Data Product Owner |
| DS | Data Steward |
| PO | Data Platform Owner |
| ENG | Data Engineering Lead / Engineers |
| SRC | Source System Owner |
| SEC | CISO / Information Security |
| PRV | Regional Privacy Officer / Legal specialist |
| RSK | Risk / Compliance / MLRO (relevant control owner) |
| MRM | Model Risk Management |
| AUD | Internal Audit |
| OPS | Data / Cloud Operations and Custodians |

## 3. RACI matrix

| Activity / decision | ES | CDO | EA | BO | DO | DPO | DS | PO | ENG | SRC | SEC | PRV | RSK | MRM | AUD | OPS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Approve enterprise data strategy and investment | A | R | C | C | I | I | I | C | I | I | C | C | C | I | I | I |
| Approve common data governance policy | I | A/R | C | C | C | C | C | C | I | I | C | C | C | C | I | I |
| Define a domain's business meaning and critical data elements | I | C | C | C | A | C | R | I | C | C | C | C | C | I | I | I |
| Prioritize business use-case outcomes | I | C | C | A | C | R | C | C | C | I | C | C | C | C | I | I |
| Approve data product scope and acceptance | I | C | C | C | C | A | R | C | R | C | C | C | C | C | I | I |
| Approve a business purpose for domain data use | I | C | C | C | A | R | C | I | I | I | C | C | C | C | I | I |
| Approve privacy assessment / transfer conditions within mandate | I | I | C | C | C | C | I | I | C | C | C | A/R | C | I | I | I |
| Define security control standards | I | C | C | I | C | I | I | C | C | C | A | C | C | C | I | R |
| Approve domain quality rules and thresholds | I | C | C | C | A | R | R | C | C | C | I | I | C | I | I | I |
| Implement pipeline and data quality tests | I | I | C | I | C | C | C | A | R | C | C | C | C | I | I | R |
| Remediate source-system data defects | I | I | C | C | A | C | R | I | C | R | I | I | C | I | I | C |
| Approve routine business access to a domain product | I | C | C | C | A | R | C | I | I | I | C | C | C | I | I | I |
| Implement, monitor, and revoke technical access | I | I | C | I | C | I | I | C | R | I | A | C | C | I | I | R |
| Approve architecture standards and material exceptions | I | C | A/R | I | C | C | I | R | C | C | C | C | C | C | I | I |
| Operate platform services and meet platform SLOs | I | I | C | I | I | C | I | A | R | C | C | I | I | I | I | R |
| Approve fraud / AML business alert definitions | I | I | C | C | A | R | C | I | C | C | I | C | C | I | I | I |
| Approve material credit-risk KPI definitions | I | I | C | A | R | C | C | I | C | C | I | I | C | I | I | I |
| Approve finance consolidation and reconciliation definitions | I | I | C | A | R | C | C | I | C | C | I | I | C | I | I | I |
| Approve model risk classification and independent validation | I | I | C | C | C | C | I | I | R | I | C | C | C | A/R | I | I |
| Approve production release under change policy | I | I | C | C | C | C | I | A | R | C | C | C | C | C | I | R |
| Declare and manage a platform/data incident | I | I | C | C | C | C | C | A | R | C | C | C | C | C | I | R |
| Conduct independent control audit | I | I | C | I | I | I | I | I | I | I | C | C | C | C | A/R | I |
| Approve domain retention and disposition schedule | I | C | C | C | A | C | R | C | C | C | C | R | C | I | I | R |

## 4. RACI interpretation controls

1. Confirm the RACI against formal job descriptions and delegated authorities before production use.
2. For privacy, legal, security, AML, and model-risk decisions, the control function's statutory or policy mandate takes precedence over a simplified RACI assignment.
3. The matrix identifies the default accountable role; a regional legal entity may require an additional formal approval before processing is permitted.
4. Internal Audit is informed or consulted only where appropriate to preserve independence; it is not a routine approver of designs or operational changes.
5. Every production data product must have a named business Data Owner, Data Product Owner, technical service owner, and escalation contact.
