# 09 — Retention, Deletion, Legal Hold and Residency

## Retention schedule

Retention periods are not invented by engineering. They must be approved per record class, jurisdiction, purpose and applicable legal/regulatory obligation by Legal, Compliance, Privacy and Records Management.

## Required schedule fields

Record class, dataset/field scope, jurisdiction, purpose, retention trigger, approved duration, disposition action, legal-hold behavior, backup treatment, owner and policy reference.

## Deletion workflow

1. Receive an approved disposition instruction.
2. Resolve all copies and downstream products using lineage.
3. Check legal holds and regulatory preservation obligations.
4. Approve and execute deletion or irreversible de-identification.
5. Propagate to replicas, caches, extracts and downstream systems according to policy.
6. Handle backups under the approved backup-expiry process.
7. Record evidence and exceptions.

## Residency and transfer

Record where data is collected, processed, stored, replicated, backed up and accessed. Cross-border movement requires review of applicable requirements and approved safeguards. Do not infer that a cloud region alone establishes compliance.

## Operational safeguards

Deletion must be idempotent, authorized and auditable. Where financial records must be retained, apply approved access restriction or de-identification rather than unauthorized destruction.
