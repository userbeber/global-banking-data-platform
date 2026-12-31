# 08 — Release Tagging and Semantic Versioning

A release tag identifies a reviewed, reproducible source state. Use annotated tags following `vMAJOR.MINOR.PATCH`.

- **MAJOR:** incompatible platform, API, or data-contract change.
- **MINOR:** backward-compatible capability.
- **PATCH:** backward-compatible correction or maintenance.

Optional pre-release tags: `v1.2.0-alpha.1`, `v1.2.0-beta.1`, `v1.2.0-rc.1`.

Create tags only from clean `main` after acceptance checks and approvals. The supplied `release-tag.sh` creates an annotated **local** tag and does not push it. Push approved tags explicitly. Do not create a release tag just because a stage commit exists.
