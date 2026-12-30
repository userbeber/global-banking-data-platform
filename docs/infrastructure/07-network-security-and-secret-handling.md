# 07 — Network Security and Secret Handling

## Local baseline

- Publish host ports on `127.0.0.1`, not all interfaces.
- Keep a dedicated Compose network.
- Use a unique local synthetic secret in `infra/local/.env`.
- Ensure `.env` is ignored and file permissions are restricted.
- Do not commit `.env`, passwords, tokens, Terraform state or plan files.
- Do not add real banking records to local storage, logs or test fixtures.

## Production target controls

A production AWS design must add workload identity, private subnets, least-privilege IAM, encryption, key management, secret management, TLS, audit trails, network segmentation, threat detection, private service endpoints, security monitoring and independent testing.

The local exercise is not a production security benchmark.
