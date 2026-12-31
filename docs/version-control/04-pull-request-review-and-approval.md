# 04 — Pull Requests, Review, and Approval

Every proposed change to `main` should use a pull request, including documentation-only changes. A PR records intent, scope, evidence, impact analysis, review discussion, and merge decision.

## Required author evidence

- Problem statement and linked issue / ADR where applicable.
- Focused file diff and clear change classification.
- Exact local test commands and their real results.
- Contract compatibility / schema evolution assessment.
- Data quality, idempotency, lineage, and replay implications.
- Security, privacy, access, and secret-handling assessment.
- Monitoring / SLA impact and rollback plan.

## Review checks

Reviewers verify correctness, maintainability, least privilege, test coverage, backward compatibility, and whether changes introduce data loss or duplicate processing. Resolve review conversations before merge.

## Solo-maintainer policy

During the learning project, set required approving reviews to zero so the author can merge their own PR, but still require the PR. When another qualified reviewer is available, require at least one independent approval. In a production banking environment, follow the institution's mandatory segregation-of-duties policy.
