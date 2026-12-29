# 11 — Disaster Recovery Architecture

## 1. Recovery design goals

Meet the service-specific RTO/RPO proposals established in Stage 7 only after dependencies, replication, backup frequency, restore throughput and tested procedures support them. Recovery targets are not guaranteed by this design document.

## 2. Failure scenarios

- Accidental deletion or corruption of object/table data.
- Source replay or duplicate ingestion.
- Broker/consumer outage and offset loss.
- Orchestrator metadata database failure.
- Region or availability-zone disruption.
- Credential/key compromise.
- Malicious or erroneous deployment.
- Catalog/metadata corruption.
- Ransomware or destructive administrative action.

## 3. Recovery controls

- Versioning or immutable retention for critical raw objects where appropriate.
- Cross-account backup isolation and protected administrative boundaries.
- Database backups with point-in-time recovery where supported.
- IaC and application artifacts retained in version control/artifact registry.
- Rebuildable Silver/Gold from retained Bronze and versioned transformation code where feasible.
- Topic retention, offsets and replay runbooks for streaming.
- Catalog/schema/contract metadata backups.
- Key recovery procedures with dual control and tested access.

## 4. Recovery sequence

1. Declare incident and establish incident commander.
2. Determine impacted region, products, data classes and recovery tier.
3. Contain compromise or stop destructive activity.
4. Restore identity, network, keys and foundational services.
5. Restore metadata/catalog and source/ingestion checkpoints.
6. Restore or replay raw/bronze data.
7. Rebuild Silver and Gold in dependency order.
8. Run reconciliation, quality, lineage and access tests.
9. Obtain product owner and control owner acceptance.
10. Resume consumers gradually and monitor error/freshness budgets.
11. Record actual RTO/RPO and lessons learned.

## 5. Local recovery exercise

The local exercise should back up a small synthetic dataset, remove or corrupt a copy, restore into a clean location, rerun an idempotent transformation, compare checksums/control totals and verify that product queries work. This validates the procedure only; it does not demonstrate multi-region AWS disaster recovery.

## 6. Test cadence and evidence

Define a risk-based cadence per tier. Record scenario, scope, data snapshot, starting/ending timestamps, achieved RTO/RPO, data-loss window, reconciliation result, defects, approvals and remediation owner. A backup job status alone is not a recovery test.
