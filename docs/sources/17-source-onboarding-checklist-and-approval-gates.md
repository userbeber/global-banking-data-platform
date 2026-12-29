# 17 — Source Onboarding Checklist and Approval Gates

## Gate 1 — Business authorization

- [ ] Business purpose and consuming data products are documented.
- [ ] Business owner, technical owner and data steward are named.
- [ ] Source owner has approved read access and extraction window.
- [ ] Data classification and permitted use are approved.

## Gate 2 — Technical discovery

- [ ] Schema/data dictionary and synthetic sample are versioned.
- [ ] Primary/natural keys and grain are documented.
- [ ] Insert/update/delete/correction semantics are understood.
- [ ] Interface, authentication, network route and rate limits are tested.
- [ ] Initial load and incremental handoff are defined.
- [ ] Retry, replay, idempotency, ordering and dead-letter behaviour are specified.

## Gate 3 — Data quality and reconciliation

- [ ] Profiling baseline is produced.
- [ ] Critical fields and business rules are approved.
- [ ] Duplicate, null, invalid, orphan and late-data handling are defined.
- [ ] Financial totals and counts reconcile where applicable.
- [ ] Source watermark and completeness evidence are captured.

## Gate 4 — Security, privacy and regional handling

- [ ] Purpose, lawful basis and permitted fields are recorded.
- [ ] Residency and cross-border transfer controls are approved.
- [ ] Least-privilege identity and secret storage are configured.
- [ ] Encryption, masking/tokenization and audit requirements are met.
- [ ] Retention, deletion, legal hold and incident contacts are documented.

## Gate 5 — Operational readiness

- [ ] Expected volume, peak, payload, retention and growth are measured or explicitly assumed.
- [ ] Freshness and completeness expectations are agreed.
- [ ] Monitoring, alerting, support ownership and escalation are documented.
- [ ] Source maintenance window and dependency failure behaviour are known.
- [ ] Restore/replay and reconciliation procedures are tested where applicable.

## Gate 6 — Approval decision

Record one decision:

- **Approved for local synthetic implementation**
- **Approved for controlled non-production integration**
- **Approved for production onboarding**
- **Conditionally approved with listed actions**
- **Blocked**

The fictional portfolio can approve only its synthetic local implementation. It cannot claim production source approval. Every real integration requires evidence and authorization from the actual source owner and control functions.
