# ADR-0018: Version-Control Governance and Branching Strategy

- **Status:** Accepted for the Stage 17 local implementation; GitHub enforcement requires manual repository configuration.
- **Date:** 2026-12-30
- **Decision owners:** Platform engineering / repository maintainers

## Context

The platform now contains executable pipelines, data contracts, infrastructure definitions, tests, and governance documentation. Direct commits to `main` are workable for the initial bootstrap but do not provide a scalable review and change-control process. Financial data systems require traceable source changes, clear ownership, controlled releases, and separation between code changes and data operations.

## Decision

Adopt short-lived feature branches and pull requests into a protected `main` branch. Use Conventional Commits, squash merge, annotated Semantic Versioning release tags, `.gitattributes`, a PR template, CODEOWNERS, and optional local Git hooks. Keep data, secrets, runtime outputs, local state, and customer information out of Git.

## Alternatives considered

1. **Direct commits to `main`:** fastest for a single developer, but weak review and control evidence.
2. **Git Flow with long-lived `develop` and release branches:** more overhead than this portfolio currently needs.
3. **Trunk-based development with short-lived branches:** selected; provides review and traceability without long-lived branch divergence.

## Consequences

- All future changes should use feature branches and PRs.
- A solo maintainer may initially use zero required approving reviews, while preserving mandatory PRs.
- Required automated checks are deferred until Stage 18 defines actual workflow names.
- Local hooks provide early feedback but do not replace GitHub-side rules or server-side secret scanning.
- Dataset versioning and rollback remain separate from Git source control.

## Security and operational considerations

The policy blocks common secret and generated-data file paths in staged changes. This is a safety net, not a complete secret scanner. Enable appropriate GitHub security features where available and never rely on hooks as the sole protection. A source-code revert does not undo previously committed data writes.
