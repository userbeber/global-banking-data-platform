# 12 — Senior Data Engineer Interview Narrative

I implemented a controlled deployment path for the Global Banking Group's local data platform. Rather than treating deployment as a single `docker compose up`, I separated infrastructure deployment from application smoke testing, introduced fail-closed preflight checks, verified persistent-volume identity, recorded deployment provenance, and documented environment promotion controls.

The local runtime intentionally uses one Redpanda broker and one SeaweedFS service under resource caps, while the Python pipeline runs in the existing WSL virtual environment. I used `--no-recreate` and explicit service names to reduce the risk of disrupting existing containers or persistent data. PostgreSQL remains outside the deployment boundary. A synthetic end-to-end smoke test validates Kafka ingestion and Bronze/Silver/Gold publication without writing to the database.

I also distinguished a local development deployment from a formal release or production deployment. Higher environments require an immutable Stage 20 release artifact, digest verification, security and operations approvals, environment-specific identity/network controls, monitoring, and a tested rollback strategy. The local proof of concept does not establish high availability, disaster recovery or regulatory readiness.
