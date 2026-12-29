# 08 — Disaster Recovery Strategy

## 1. Recovery design principles

1. Protect source-of-truth systems; the analytics platform must not become an accidental operational system of record.
2. Separate backup from replication. Replication can copy corruption or deletion; backups provide a recoverable point in time.
3. Encrypt backups, control access, log restore activity and periodically test credential/key recovery.
4. Preserve immutable or protected copies for approved regulatory and audit retention periods.
5. Prioritize by approved business tier and dependency order.
6. Reconcile data after restoration before republishing a product.

## 2. Recovery patterns

| Pattern | Description | Advantages | Risks / suitability |
|---|---|---|---|
| Backup and restore | Restore data and services from protected backups | Lower cost and simple operating model | Longer RTO; restore time and backup integrity must be tested |
| Pilot light | Keep minimal core infrastructure/configuration ready | Faster recovery than rebuild-from-zero | Requires automation, tested credentials and dependency readiness |
| Warm standby | Reduced-capacity secondary environment | Faster scale-up | Higher cost; replication and failover complexity |
| Active-active | Multiple live serving regions | Potentially lowest interruption for selected workloads | Highest cost/complexity; consistency, routing and split-brain controls needed |

Select a pattern per service tier; do not assume active-active is always appropriate.

## 3. Recovery sequence (illustrative)

1. Declare incident and assign incident commander.
2. Protect evidence and determine incident scope (availability, cyber, corruption, region, operator error).
3. Confirm clean recovery point and required approvals.
4. Recover network, identity, secrets/key access and platform control plane.
5. Restore metadata/catalog and storage controls.
6. Restore or recreate Kafka/event state and ingestion offsets as applicable.
7. Restore orchestration, transformation compute and serving endpoints.
8. Replay source events from approved offsets where necessary.
9. Run schema, quality, reconciliation, lineage and security checks.
10. Obtain data product owner and business consumer acceptance.
11. Resume scheduled processing and communicate service status.
12. Preserve evidence and conduct post-incident review.

The actual sequence depends on the selected architecture and must be represented in executable runbooks.

## 4. Cyber recovery

For ransomware or credential compromise, do not restore into a potentially compromised trust domain without security approval. Use protected recovery credentials, known-good infrastructure definitions, malware scanning, secret rotation and forensic evidence preservation.

## 5. Local portfolio boundary

The WSL2/Docker Compose environment can demonstrate file backup, database dump, object-store backup, restore, replay and reconciliation. It cannot demonstrate independent power, network, availability zone or regional failure. Production AWS designs must separately specify multi-AZ/region resources, replication, backup vault protection, key management and tested failover.
