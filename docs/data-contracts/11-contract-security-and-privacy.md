# 11 — Contract security and privacy

- Use pseudonymous customer and payment references in event payloads where possible.
- Do not add names, full addresses, account credentials, card security codes or authentication secrets to the shared payment event.
- Classify fields and document purpose limitation, retention and regional transfer rules.
- Encrypt transport and storage; authenticate producers and consumers.
- Authorize schema registration separately from event publication.
- Restrict access to rejected payloads because invalid records can still contain sensitive data.
- Redact payload values from logs and metrics; use event IDs and rule IDs for diagnostics.
- Do not treat JSON Schema validation as a security boundary or proof of regulatory compliance.
