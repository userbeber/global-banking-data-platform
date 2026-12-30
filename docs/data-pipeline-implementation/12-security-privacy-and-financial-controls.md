# 12 — Security, Privacy and Financial Controls

- Use only synthetic Stage 12 fixtures.
- Read SeaweedFS credentials from ignored `infra/local/.env`.
- Never print or serialize credentials.
- Keep service ports loopback-bound.
- Preserve the source event in Bronze.
- Quarantine malformed or contract-invalid messages.
- Retain amounts as integer minor units.
- Aggregate currency amounts separately.
- Do not infer fraud, AML status, regulatory compliance or FX rates.
- Do not alter PostgreSQL.
- Ensure manifests contain no credentials or unnecessary personal data.
