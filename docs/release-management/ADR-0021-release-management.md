# ADR 0021 — Controlled release management

- **Status:** Proposed for Stage 20 implementation
- **Decision date:** 2026-12-31
- **Scope:** Global Banking Data Platform educational proof of concept

## Context

Stages 17–19 provide version-control governance, CI/CD validation and automated tests. The project now needs a formal bridge between a tested commit and a future deployment. The enterprise data platform also has independently versioned pipelines, schemas, data contracts, DQ rules, infrastructure and potentially models.

## Decision

1. Use SemVer 2.0.0 for artifacts with a defined compatibility contract.
2. Identify releases using unique annotated Git tags tied to an exact approved commit.
3. Use GitHub Releases as the human-facing release record and asset distribution surface.
4. Require a machine-readable JSON release manifest with component versions, commit identity, artifact SHA-256 digests, evidence, approvals and operational references.
5. Require readiness gates and risk-based approvals before publication.
6. Keep release publication separate from Stage 21 deployment.
7. Preserve immutable release history; corrections create a new version.
8. Never include secrets, Terraform state, local databases or real banking data in release assets.

## Consequences

Positive: reproducible release identity, better auditability, explicit component compatibility, safer rollback planning and traceability from issue to deployment.

Trade-offs: additional release administration, need for evidence retention, explicit component version ownership and approval coordination.

## Not decided here

- Production release version for this repository.
- Production signing key and tag-verification implementation.
- Registry destination for deployable artifacts.
- Organization-level approver identities and retention period.
- Production deployment strategy; that is Stage 21.

## References

- Semantic Versioning 2.0.0: https://semver.org/spec/v2.0.0.html
- Git tagging documentation: https://git-scm.com/book/en/v2/Git-Basics-Tagging
- GitHub release management: https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository
- GitHub immutable releases: https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases
