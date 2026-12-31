# 11 — Release readiness checklist

Use this checklist for each candidate. Mark an item complete only when its evidence reference is recorded.

## Source and version
- [ ] Exact source commit is merged to protected `main`.
- [ ] Working tree is clean and release commit equals fetched `origin/main` (or an explicitly approved release commit reachable from `main`).
- [ ] SemVer is valid, unique and consistent with compatibility impact.
- [ ] Annotated tag plan points to the exact approved commit.
- [ ] Independent component versions are recorded.

## Build, test and security
- [ ] All required CI checks pass for the exact commit.
- [ ] Unit, integration, end-to-end and regression evidence is recorded where applicable.
- [ ] Contract/schema compatibility and consumer migration evidence is recorded.
- [ ] Data-quality, record-count and reconciliation checks pass.
- [ ] Security/dependency/secret checks are reviewed; exceptions are approved and time-bound.
- [ ] SBOM and provenance/attestation are attached where required by policy.
- [ ] Performance evidence is available for material performance changes.
- [ ] UAT/business acceptance is recorded when business behavior changes.

## Release package and operations
- [ ] Manifest fully identifies commit, components, artifact digests, evidence and approvals.
- [ ] Configuration contains secret references only; no secret values.
- [ ] Archive safety review excludes secrets, state, local data, virtual environments and caches.
- [ ] Release notes are complete and accurate.
- [ ] Migration/backfill/replay plan and consumer impact are reviewed.
- [ ] Rollback and data recovery plans are documented.
- [ ] Monitoring, alerting, support ownership and operator runbook are ready.

## Approval and publication
- [ ] Required role approvals are recorded with identities and UTC timestamps.
- [ ] Any risk waiver includes owner, compensating controls and expiry.
- [ ] Existing tag/release collision check passed.
- [ ] Draft release assets and checksums are verified.
- [ ] Publication explicitly authorized.
- [ ] Published release URL, commit and digests recorded.

**Important:** Stage 20 ends at an approved, identifiable release. Production deployment is Stage 21.
