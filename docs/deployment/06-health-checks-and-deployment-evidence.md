# 06 — Health Checks and Deployment Evidence

## Health checks

The local verifier checks:
- The exact named containers are running.
- Redpanda responds to `rpk cluster info` from inside the broker container.
- SeaweedFS accepts a TCP connection on `127.0.0.1:8333`.
- Each service is attached to its expected named data volume.
- Current Compose service status can be displayed.

## Deployment evidence

A completed manifest should record:
- A unique deployment ID and environment.
- Full source commit SHA and SemVer/release identifier.
- UTC deployment time.
- Component image/runtime versions and statuses.
- Test, Compose, infrastructure and pipeline smoke-test outcomes.
- Release and operational approvals for staging/production.
- Persistence-safety assertions and rollback method.

Do not place passwords, API tokens, access keys, private keys, `.env` contents or customer data in a deployment manifest. Keep operator identities and approval evidence in the approved audit system, not in secret-bearing fields.
