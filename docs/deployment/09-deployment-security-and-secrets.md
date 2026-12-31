# 09 — Deployment Security and Secrets

- `infra/local/.env` is a populated local secret file. It must remain Git-ignored and owner-only (`0600` or stricter).
- Deployment scripts verify existence and permissions without printing the file or parsing its secret values.
- The Docker Compose endpoints are bound to loopback as defined by Stage 15.
- Local credentials are development-only and must never be reused in cloud or production environments.
- Do not paste credentials, tokens, private keys, connection strings or environment dumps into chat, logs, pull requests or ZIP packages.
- Deployment manifests and CI artifacts must not include `.env`, generated data, Terraform state or provider binaries.
- Use a managed secret store and short-lived workload identity for any approved cloud environment; do not embed cloud keys in source files or workflow YAML.
