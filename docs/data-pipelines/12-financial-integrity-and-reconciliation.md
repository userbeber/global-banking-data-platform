# 12 — Financial Integrity and Reconciliation Controls

Financial controls are release gates, not optional dashboard checks.

## Amount and currency handling

- Preserve amounts in integer minor units or fixed-precision decimal according to the approved currency reference and product definition.
- Never use binary floating point for authoritative financial calculations.
- Carry currency code with every amount; aggregate only within a currency unless a documented FX translation is applied.
- Record FX source, rate type, rate value/precision, effective timestamp, base/quote currency and translation policy.
- Distinguish transaction, settlement, account and functional/reporting currency.

## Payment controls

- Count events by business date, source, region, currency and status.
- Compare source accepted/produced counts to landed, validated, quarantined and processed counts.
- Reconcile payment amount totals by currency and lifecycle state.
- Detect duplicate event identities and conflicting payloads for the same identity.
- Track reversals, returns, cancellations and corrections as explicit lifecycle/business events.
- Compare payment processing and settlement feeds; do not infer settlement from initiation or authorization.

## Ledger controls

- Validate journal completeness and balanced debits/credits at the defined accounting grain and currency.
- Preserve journal ID, line identity, legal entity, accounting date/period, account and posting status.
- Reconcile subledger-to-general-ledger totals and opening + movement = closing balance where the source model supports the control.
- Keep unposted, posted, reversed and adjusted states distinct.

## Consolidation and regulatory release

- Validate entity hierarchy and intercompany treatment.
- Apply approved period close and FX translation rules.
- Record all exclusions, overrides and adjustments with approval evidence.
- Certify report dataset version, calculation logic, source snapshot and as-of timestamp.
- Corrections after certification must create a traceable revised publication, not overwrite history invisibly.

## Control outcomes

Every control produces pass/fail/warning, observed values, threshold/rule version, run ID, owner and evidence location. A failed critical control blocks certification and triggers escalation under the operational runbook.
