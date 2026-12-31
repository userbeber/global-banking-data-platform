# 03 — Commit Messages and Change History

Use Conventional Commits with a present-tense / imperative summary:

`type(scope): summary`

Allowed types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`.

A commit should represent one coherent change. Avoid mixed commits that combine unrelated pipeline, governance, infrastructure, and documentation changes. Add body text when a reviewer needs design rationale, compatibility notes, data migration requirements, risk, or rollback instructions.

Examples:

- `feat(streaming): add payment event deduplication`
- `fix(contracts): reject unsupported currency codes`
- `docs(architecture): clarify lakehouse trust boundaries`
- `test(finance): cover ledger balance invariants`

Do not include passwords, customer identifiers, raw event samples, or private incident details in commit messages.
