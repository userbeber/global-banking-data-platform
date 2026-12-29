# 13 — Security, Governance and Data Residency

## Controls

- Encrypt objects and table metadata at rest using approved KMS keys; enforce TLS in transit.
- Apply least-privilege IAM roles and catalog/table permissions.
- Use Lake Formation or equivalent policy enforcement where selected and tested.
- Separate duties between platform operators, data owners, stewards, report approvers and security administrators.
- Classify fields and products; apply masking, tokenization or restricted access for customer identifiers and sensitive attributes.
- Log access, policy changes, table changes, query activity and privileged operations.
- Keep secrets in a secret-management service, not in code, notebooks, Git or query logs.

## Data residency

Global consolidation does not automatically authorize unrestricted cross-border replication. Classify data by jurisdiction and legal basis. Store and process restricted data in approved regions; create aggregated or tokenized cross-region products only after legal/privacy approval. Replication, backups, support access and ML training locations are all in scope.

## Local proof of concept

All fixtures are synthetic. Never add real customer, payment, cardholder or staff information to the public repository.
