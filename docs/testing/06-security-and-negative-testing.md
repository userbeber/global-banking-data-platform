# 06 — Security and Negative Testing

## Automated security checks

- `Settings` must not include S3 access or secret key values in its generated representation.
- A populated `infra/local/.env` must be ignored and untracked.
- Stage 18 delivery-artifact checks must continue to block `.env`, private keys, Terraform state, credentials, generated datasets, local databases and output folders.
- Synthetic golden fixtures remain permitted source inputs.
- Tests must use fake marker credentials inside a temporary directory and must not read or print the real local `.env`.

## Negative scenarios

Test both authorized and unauthorized/malformed behavior: missing credentials fail closed; invalid currency, negative amount, missing key and duplicate IDs are rejected; protected repository paths are blocked. These tests exercise local code and policy helpers; they are not a penetration test or proof of complete access-control enforcement.

## Explicit exclusions

No real credentials, AWS tokens, private keys, production IAM roles, customer records or external banking endpoints are used. There is no live payment or account action.
