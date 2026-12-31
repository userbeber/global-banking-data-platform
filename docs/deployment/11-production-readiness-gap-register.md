# 11 — Production Readiness Gap Register

| Capability | Stage 21 local implementation | Production requirement |
|---|---|---|
| Compute | One WSL host and Docker containers | Managed compute, multi-AZ design and autoscaling where justified |
| Streaming | One local Redpanda broker | Replicated multi-node/managed service, ACLs, TLS and tested failover |
| Object storage | One local SeaweedFS instance | Durable managed object storage, encryption, policy, lifecycle and replication |
| Database | Existing separate local PostgreSQL | HA service, backups, access controls and recovery tests |
| Identity | Local environment credentials | Enterprise federation and short-lived workload identity |
| Network | Isolated Docker bridge and loopback host ports | Private network segmentation, endpoints, DNS and egress controls |
| Deployment | Operator-run shell scripts | Reviewed CI/CD with immutable artifacts and approvals |
| Observability | CLI health checks and local logs | Centralized logs, metrics, traces, alerts and on-call ownership |
| Recovery | Persistent local volumes | Tested backups, restore and DR against RTO/RPO |
| Security | Local safeguards | Threat model, penetration testing, encryption/key management and audit |
| Governance | Documentation and manifests | Enforced ownership, access reviews, retention and regulatory evidence |
| FinOps | Laptop caps and no cloud resources | Budgets, tagging, forecasts, anomaly alerts and unit economics |

Do not claim the local deployment is production-ready.
