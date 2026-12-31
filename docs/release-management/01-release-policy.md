# 01 — Release policy

## Policy statement

A release is the formal declaration that a specific, tested and approved combination of application code, pipelines, data contracts, schemas, infrastructure, dependencies and configuration references is ready for controlled deployment. Release approval and deployment are separate control points.

## Release identity

Every release MUST identify:

- repository and exact 40-character Git commit SHA;
- unique SemVer tag and release channel (candidate, stable or hotfix);
- versions of application, pipelines, contracts, schemas, infrastructure, data-quality rules and models where applicable;
- non-secret configuration references and compatibility assumptions;
- release artifact names and SHA-256 digests;
- test, data-quality, contract, security, performance and UAT evidence as applicable;
- SBOM and provenance/attestation references when generated;
- migration, rollback/recovery and operational runbook references;
- named approvals and timestamps.

The release must be reproducible from the identified source state and approved dependency inputs. A source branch name or the word `latest` is never a sufficient release identity.

## Source control rules

- Normal release candidates are cut from a reviewed commit on protected `main`.
- The working tree must be clean, and local `main` must equal the fetched `origin/main` before a release plan is accepted.
- Use an annotated Git tag. Use a signed annotated tag when the repository has a managed signing key and verification process.
- Never move, reuse, or force-update a published release tag.
- Do not force-push protected branches or rewrite shared history.
- PRs remain the only normal path for source changes into `main`; retain squash-only merge policy.

## Separation of duties

A release should have distinct accountable roles:

| Role | Responsibility |
|---|---|
| Release Manager | Coordinates readiness, version, notes, manifest and publication. |
| Platform Engineering Owner | Confirms code, CI, infrastructure and operational readiness. |
| Data Product / Domain Owner | Accepts business behavior, data contracts, quality and reconciliation impact. |
| Security Owner | Reviews security evidence, dependencies, secrets and provenance. |
| Change Authority | Grants production change approval according to organizational policy. |

In a learning environment one person may perform several roles, but the manifest must not pretend independent approvals occurred. Production banking environments should enforce separation of duties through repository/environment permissions and the organization's change process.

## Non-negotiable release controls

A release MUST NOT proceed with failed mandatory tests, unresolved critical/high security findings without an approved exception, incompatible consumer changes without a migration plan, unknown data-quality impact, missing rollback/recovery instructions, or missing required approvals.

A waiver must identify the risk, business impact, compensating control, owner, expiry and approving authority. A verbal waiver is not evidence.
