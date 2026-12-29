# 06 — Security, privacy and compliance requirements

## 1. Purpose and limitations

These are portfolio design controls for a fictional multinational bank. They are not legal advice, certification or a claim that the project meets every requirement of GDPR, PCI DSS, Basel/BCBS 239, FATF recommendations or any national banking rule. Applicable controls must be confirmed by qualified legal, privacy, security and compliance owners for each jurisdiction and processing purpose.

The repository and local demonstrations use synthetic data only. They must never contain real customer information, real account numbers, production payment data, cardholder data, credentials or confidential bank documents.

## 2. Security and privacy requirements

| ID | Priority | Requirement | Verification |
|---|---|---|---|
| SEC-001 | Must | The platform shall authenticate every human or service principal before access to protected product interfaces. | Unauthenticated access test. |
| SEC-002 | Must | Authorization shall follow least privilege and deny access by default. | Positive/negative role matrix tests. |
| SEC-003 | Must | Access decisions shall consider role and, where required, data classification, purpose, jurisdiction and environment. | Policy test matrix. |
| SEC-004 | Must | Secrets shall be supplied through a secret manager or protected local environment and shall never be committed to Git. | Secret scan and repository check. |
| SEC-005 | Must | Sensitive data shall be encrypted in transit using approved transport security and at rest using platform-approved encryption. | Configuration inspection and transport test. |
| SEC-006 | Must | Privileged actions, access-policy changes and access to restricted data shall produce tamper-resistant audit evidence appropriate to the environment. | Audit-log test and retention review. |
| SEC-007 | Must | Only the minimum attributes required for a declared product purpose shall be collected and exposed. | Data minimization review. |
| SEC-008 | Must | Direct identifiers shall be tokenized, masked or otherwise protected in analytical use where the approved purpose does not require direct identity. | Data scan and access test. |
| SEC-009 | Must | Data transfer between regions shall be governed by documented legal basis, transfer mechanism, residency policy and approval from authorized owners. | Design/control review; local test validates policy metadata only. |
| SEC-010 | Must | Retention, deletion and legal-hold requirements shall be configurable by data class and jurisdiction and shall preserve required audit evidence. | Lifecycle test and policy review. |
| SEC-011 | Must | Non-production environments shall use synthetic or formally approved masked data; production data shall not be copied into the portfolio environment. | Repository, storage and fixture scan. |
| SEC-012 | Must | CI shall run secret and dependency vulnerability checks and shall fail on configured critical findings unless an authorized, expiring exception exists. | CI evidence. |
| SEC-013 | Must | Fraud/AML outputs shall be labeled as decision-support signals; automated adverse action or regulatory submission is out of scope. | UI/API and workflow negative test. |
| SEC-014 | Should | The platform shall support recording data subject or customer privacy requests and tracking downstream handling status in a simulated workflow. | Request workflow test. |

## 3. Access model

Use named roles aligned with Stage 3: Data Product Owner, Data Owner, Data Steward, Data Engineer, Analyst, Investigator, Risk Analyst, Finance Controller, Regulatory Reporting Officer, Security Administrator and Auditor. Roles are examples; a real deployment must map them to the bank's identity provider and approved access policy.

Separate administrative, engineering, analytical and investigative duties. Developers must not grant themselves production privileges. Privileged access should be time-bound and reviewed.

## 4. Classification model

The fictional design uses four labels:

- **Public:** approved for unrestricted publication.
- **Internal:** business information for authenticated workforce use.
- **Confidential:** customer, account, payment, credit or sensitive business information requiring restricted access.
- **Restricted:** highly sensitive identity, investigation, authentication or legally protected information with tightly controlled purpose and access.

The actual classification taxonomy must be aligned with the bank's policy. Classification is attached to datasets and fields and inherited by derived products unless an approved assessment changes it.

## 5. Regulatory/control mapping themes

| Framework / theme | Design concern to assess | Evidence expected in this portfolio |
|---|---|---|
| GDPR and relevant regional privacy laws | Lawful purpose, minimization, rights, retention, transfer and privacy by design | Data inventory, purpose metadata, retention rules, access controls and simulated request workflow. |
| PCI DSS | Protection of cardholder data environment and scope reduction | No real card data; synthetic-only fixtures; explicit exclusion of PAN/CVV storage. Any real card integration requires specialist scoping. |
| Basel / BCBS 239 principles | Risk data aggregation, accuracy, completeness, timeliness, adaptability and governance | Lineage, reconciliations, metadata, quality controls and controlled reporting evidence. |
| FATF / AML obligations and local law | Risk-based monitoring, investigation evidence, governance and record handling | Synthetic alert-to-case traceability and disposition workflow; no live filing. |
| Local banking and data-residency rules | Jurisdictional processing, transfer and retention restrictions | Region/purpose metadata and policy decision records pending legal review. |

## 6. Security operating controls

- Separate local, test and any future cloud credentials.
- Use non-root containers where practical and pin dependency versions.
- Limit exposed ports to the local host unless intentionally required.
- Keep object storage, databases and message brokers off public interfaces.
- Run dependency and secret scans in CI.
- Record access reviews and exception expiry.
- Rotate and revoke credentials if accidental exposure is suspected.
- Do not include secrets, token values or real personal data in logs, screenshots or issue reports.

## 7. Incident and breach handling

A suspected disclosure or unauthorized access must be treated as an incident: contain access, preserve relevant logs, rotate/revoke exposed credentials, determine affected data and consumers, notify the designated security/privacy owner and follow the applicable legal escalation process. The portfolio documents a simulated runbook; a real organization must use its approved incident response plan.
