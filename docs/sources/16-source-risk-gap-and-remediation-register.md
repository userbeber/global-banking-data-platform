# 16 — Source Risk, Gap and Remediation Register

All risks below are portfolio design risks, not claims that a real system has failed.

| Risk ID | Source(s) | Risk / gap | Impact | Required mitigation | Owner role | Gate |
|---|---|---|---|---|---|---|
| SR-01 | All | Source ownership or access approval missing | Unauthorized or delayed ingestion | Record accountable owner and written access approval | Source System Owner | Block onboarding |
| SR-02 | Core Banking, Payments | No stable keys or unclear identifier scope | Incorrect joins and duplication | Define namespaced keys, legal entity and correlation IDs | Domain Data Owner | Block product certification |
| SR-03 | Payments, Fraud, AML | Duplicate, late or out-of-order events | Incorrect status, score and case metrics | Idempotency, dedupe, event-time handling, replay tests | Integration Lead | Block production release |
| SR-04 | Core Banking, Finance | Monetary precision or currency semantics unclear | Incorrect balances/consolidation | Decimal types, currency dimensions, control totals and reconciliation | Finance Data Owner | Block financial publishing |
| SR-05 | CRM, AML, Fraud | Sensitive data replicated beyond approved purpose | Privacy/confidentiality breach | Field minimization, role controls, tokenization and approval | DPO / MLRO / CISO | Security blocker |
| SR-06 | FX | Provider licence or fallback not defined | Invalid or unauthorized valuation | Approve rate hierarchy, source terms, fallback and stale-rate policy | Treasury Owner | Block valuation output |
| SR-07 | Lending, Finance | Exposure/ledger definitions conflict | Misleading risk reporting | Govern metric definitions and reconciliation | CRO / CFO delegates | Block reporting sign-off |
| SR-08 | Reference Registry | Effective dating/version history absent | Historical reports change unexpectedly | Immutable versions and valid-time model | Reference Data Steward | Block reference release |
| SR-09 | All | Schema changes are not communicated | Pipeline failures or silent data corruption | Versioned contracts, compatibility tests and change notice | Source Owner | Block schema promotion |
| SR-10 | All | Full extracts overload operational source | Source outage or latency | Read replicas, bounded extraction, throttling and windows | Source Technical Owner | Block extraction |
| SR-11 | All | No measured peak/payload profile | Under/over-provisioning | Profile p50/p95/max, burst factor and retention | Platform Capacity Owner | Capacity approval required |
| SR-12 | All | No delete/correction semantics | Stale or inconsistent records | Define tombstones, correction events and replay policy | Data Owner | Block certified product |

## Risk review cadence

Review high/critical risks at source onboarding, schema changes, major incidents and product certification. Record decision, accepted residual risk, approver and expiry/review date. Risk acceptance cannot waive legal or security prohibitions.
