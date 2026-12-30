# 14 — Incident, Problem and Change Management

## Incident severity

Severity is determined by customer/business impact, financial integrity, regulatory reporting, privacy/security exposure, scope and duration. Exact severity thresholds and on-call commitments require operational approval.

## Response stages

1. Detect and acknowledge using the approved support model.
2. Establish affected assets, products, consumers and time window.
3. Protect integrity: pause publication or quarantine data if continued processing could propagate harm.
4. Contain and preserve logs, offsets, checkpoints and source evidence.
5. Recover using approved replay/backfill with idempotency safeguards.
6. Reconcile row counts, control totals, ledger balances and downstream outputs.
7. Communicate status and impact to stakeholders.
8. Complete root-cause and corrective/preventive actions.

## Problem management

Track recurring failure patterns, systemic risks, technical debt and control gaps. Actions require owners and due dates; verify effectiveness after implementation.

## Change management

Classify changes by risk. Schema-breaking, privacy, access, retention and financial-control changes require explicit approval and tested migration. Link changes to pull requests, pipeline versions, runbooks and evidence.
