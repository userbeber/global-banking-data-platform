# 16 — Privacy, Classification and Retention in Data Models

## Classification examples

| Data class | Example | Model control |
|---|---|---|
| Public/reference | Published country and currency codes | Integrity and provenance |
| Internal | Product code, non-sensitive operating metadata | Role-based internal access |
| Confidential | Customer profile, account relationship, loan facility | Least privilege, masking, purpose limitation |
| Restricted | Tokenized identity reference, investigation details, fraud evidence | Narrow case-based access, audit, encryption, monitored export |

## Data minimization

- Store only attributes required for declared purpose and retention.
- Use tokenized identity/account references in broad analytical datasets.
- Do not put raw cardholder data, authentication secrets or national identity document images in this reference model.
- Separate identity resolution and sensitive evidence stores from general analytics.

## Retention and deletion

Retention is jurisdiction-, record-type- and legal-hold-dependent. Do not invent one global retention period. Each dataset must reference an approved schedule, legal basis, jurisdiction, deletion/erasure workflow and evidence of disposition. Immutable audit or financial records may require controlled tombstone, restriction or archival rather than immediate physical deletion.

## Non-certification statement

This portfolio demonstrates design controls; it does not claim GDPR, PCI DSS, Basel, BCBS 239 or any other certification or legal compliance. Legal, privacy, security and regulatory owners must approve the applicable controls for a real institution.
