# 15 — Production Readiness Gap Register

| Capability | Local Stage 15 | Production requirement |
|---|---|---|
| Object storage | Single SeaweedFS node | Approved cloud/object storage with redundancy and lifecycle controls |
| Streaming | Single Redpanda broker | Multi-AZ broker cluster or managed service, replication and ACLs |
| Database | Existing local PostgreSQL | HA database, backups, encryption, monitoring and controlled access |
| Network | Local Docker bridge, loopback ports | Private network, segmentation, endpoints, egress control and DNS |
| Identity | Local demo credentials | Enterprise identity, workload roles, MFA and short-lived credentials |
| Encryption | Local service defaults | Approved TLS, key management, rotation and audit |
| Observability | CLI checks and logs | Central metrics, logs, traces, alerting and incident operations |
| Recovery | Named volumes | Tested backup, restore and DR procedures meeting Stage 7 |
| Governance | Documentation/registers | Enforced policies, access reviews, audit evidence and owner attestation |
| Cost | Local resource caps | Budgets, tagging, forecasts and unit-cost monitoring |

Do not describe this laptop deployment as production-ready.
