# Stage 15 Package Index

| Path | Purpose |
|---|---|
| `infra/local/compose.yaml` | Profile-based local infrastructure: SeaweedFS S3 endpoint and Redpanda broker |
| `infra/local/.env.example` | Local-only configuration template |
| `infra/local/.gitignore` | Excludes local environment secrets |
| `infra/terraform/aws-reference/` | Disabled-by-default AWS S3 foundation reference |
| `scripts/infra/` | Safe start, stop and validation commands |
| `docs/infrastructure/` | Infrastructure build, security, operations and recovery documentation |
| `docs/infrastructure/local-service-catalog.csv` | Local service, port and resource inventory |
| `docs/infrastructure/resource-budget.csv` | Conservative resource budgets for this laptop |
| `docs/diagrams/stage-15-infrastructure-topology.mmd` | Editable local and AWS infrastructure topology |
| `docs/diagrams/stage-15-network-boundaries.mmd` | Editable network and trust-boundary diagram |
| `docs/diagrams/stage-15-storage-and-streaming-path.mmd` | Editable storage and streaming data path |
| `docs/adr/0016-local-first-infrastructure-foundation.md` | Architecture Decision Record |
| `docs/roadmap/stage-14-package-index.md` | Preserved Stage 14 package index |
| `docs/roadmap/stage-15-acceptance-criteria.md` | Stage completion criteria |
| `README_STAGE_15.md` | Installation, safe operating sequence and handoff guide |

Local services are development infrastructure only. AWS resources are disabled by default. Existing PostgreSQL services and volumes are not modified.
