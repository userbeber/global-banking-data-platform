# 15 — Source Security, Privacy and Data Classification

## Classification model

| Class | Examples | Default control |
|---|---|---|
| Public | Approved public FX/reference data | Integrity validation and licence/terms check |
| Internal | Non-sensitive reference mappings, operational metadata | Authenticated access and change audit |
| Confidential | Customer/account relationship attributes, credit information | Least privilege, encryption, purpose limitation and masking |
| Restricted | Payment credentials, authentication secrets, AML case details, sensitive fraud investigations | Explicit approval, strict need-to-know, segregation, immutable audit and minimized replication |

Classification must be assigned field-by-field where a dataset mixes categories. This taxonomy is a project design model; the fictional bank's Data Protection Officer and Information Security function would approve the real classification standard.

## Required controls

- Use synthetic data only in the public repository and local portfolio environment.
- Store secrets in environment variables or a secret manager; never commit tokens, passwords, keys or private certificates.
- Use separate identities for source extraction, orchestration, transformation and analysts.
- Prefer read-only, scoped extraction identities.
- Encrypt transport and storage in a real deployment; define key ownership and rotation.
- Mask or tokenize direct identifiers in non-production environments.
- Restrict cross-region movement until purpose, legal basis, residency and transfer controls are approved.
- Log access and privileged actions without copying sensitive payloads into logs.
- Define retention, deletion, legal hold and subject-right handling with Legal/Privacy.
- Restrict raw Bronze data; publish curated, purpose-specific products through controlled interfaces.

## Payment card data

The portfolio must not ingest or persist primary account numbers, card verification codes, PIN data or authentication secrets. If payment-card scope is represented, use synthetic tokens and document the intended boundary. PCI DSS scope must be assessed by qualified owners for an actual environment; this project must not claim certification.

## AML and financial-crime confidentiality

Use fabricated case IDs and fictional narrative text only. Do not expose suspicious-activity report details or confidential investigative material in public artifacts. Downstream sharing requires a documented purpose, approved field list and authorized consumer group.

## Approval gate

Before any source onboarding: classification, purpose, lawful basis, regional handling, retention, consumer role, access logging and incident contact must be documented and approved by the appropriate fictional owner roles.
