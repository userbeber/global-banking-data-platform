# 16 — Pipeline Security and Privacy Controls

This document covers controls at pipeline boundaries. The full enterprise governance, metadata, retention and policy framework is addressed in Stage 14.

## Identity and access

- Use workload identities/roles rather than embedded user credentials.
- Grant source read, raw write, curated read/write and product consumer permissions separately.
- Use least privilege at storage, catalogue, topic, table, API and orchestration levels.
- Separate production, test and development identities and environments.
- Restrict quarantine and Bronze access because raw records may contain unnecessary sensitive attributes.

## Data minimization

- Identify the minimum attributes required for each product and consumer.
- Tokenize or pseudonymize identifiers where the use case permits.
- Do not copy government identity documents, full card/account credentials, authentication secrets or unrelated KYC evidence into analytics products.
- Use masked synthetic data for development and demos.
- Apply regional residency and cross-border transfer rules before replication or consumer access.

## Encryption and secrets

Use approved encryption in transit and at rest, managed key policies and rotation. Retrieve secrets from a managed secret store in deployed environments; never commit credentials, connection strings with passwords, private keys or access tokens. Avoid secrets in logs and pipeline parameters.

## Audit and retention

Record who/what accessed, changed, published or exported a dataset, under which identity and approval. Retain raw, curated, quarantine, checkpoints and audit information according to approved legal, operational and privacy schedules. Deletion/erasure requests must propagate according to the governed policy while preserving legally required records and audit trails.

## Sensitive decisioning

Fraud and AML outputs are sensitive risk indicators. Apply purpose limitation, role-based access, explainable provenance, controlled human review and documented correction processes. A risk alert is not a finding of guilt or proof of misconduct.
