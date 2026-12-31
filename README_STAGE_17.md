# STAGE 17 — VERSION CONTROL GOVERNANCE AND IMPLEMENTATION

## 1. Purpose

Stage 17 establishes a repeatable, auditable version-control workflow for the Global Banking Group data platform. It builds on the existing Git repository and the published Stage 16 implementation.

This stage focuses on source-code and configuration governance. It does **not** implement CI/CD, automated deployments, Kubernetes delivery, or production release automation; those belong to Stage 18 and later stages.

## 2. Target operating model

Use lightweight trunk-based development:

- `main` is the protected, integration-ready branch.
- Work happens on short-lived branches created from an up-to-date `main`.
- Changes reach `main` through pull requests (PRs), review, and merge.
- Use squash merging to keep the main history understandable.
- Never force-push to `main`, rewrite shared history, or delete the protected branch.
- Keep commits small and logically focused.

For a solo-maintained portfolio, a PR can be opened and self-merged without an approval requirement. When additional engineers join, require at least one independent approval and code-owner review for sensitive paths.

## 3. Branch naming

Allowed branch prefixes:

| Prefix | Use | Example |
|---|---|---|
| `feat/` | New capability | `feat/payment-reconciliation` |
| `fix/` | Defect correction | `fix/duplicate-event-key` |
| `docs/` | Documentation only | `docs/stage-17-runbook` |
| `refactor/` | Internal restructuring | `refactor/storage-client` |
| `test/` | Test-only change | `test/payment-contract-cases` |
| `chore/` | Maintenance | `chore/update-dependencies` |
| `hotfix/` | Urgent production correction | `hotfix/payment-ingestion` |
| `release/` | Release preparation | `release/v1.0.0` |

Use lowercase words separated by hyphens. Avoid names, ticket identifiers that expose confidential information, spaces, and vague names such as `work` or `test2`.

## 4. Commit convention

Commit subjects use Conventional Commits:

```text
<type>(<scope>): <imperative summary>
```

Examples:

```text
feat(pipeline): add payment event deduplication
fix(storage): validate object key before upload
docs(governance): document data ownership boundaries
test(contracts): add invalid currency cases
chore(deps): pin stage 17 tooling
```

Supported types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, and `revert`.

Keep the subject concise (maximum 100 characters). Use the commit body to explain **why** a change is needed, important design choices, and any compatibility or operational implications. Use `BREAKING CHANGE:` in the body for incompatible changes.

## 5. Pull request workflow

1. Synchronize local `main` with `origin/main`.
2. Create a branch with an approved prefix.
3. Make one logical change and add/update tests and documentation.
4. Run the relevant local tests and the repository governance audit.
5. Commit using the prescribed format.
6. Push the feature branch, not `main`.
7. Open a PR against `main` using `.github/PULL_REQUEST_TEMPLATE.md`.
8. Review the diff, test evidence, security impact, data-contract compatibility, and rollback plan.
9. Resolve all conversations and merge using squash merge.
10. Delete the merged feature branch and synchronize local `main`.

The PR template is a checklist, not evidence that tests passed. Authors must supply actual command output or CI links.

## 6. What belongs in Git

Commit:

- Python, SQL, shell scripts, tests, and application source code.
- Architecture decisions, runbooks, diagrams, and governance policies.
- Data contracts, JSON Schemas, migration scripts, and small synthetic test fixtures.
- Terraform source, provider lock files, container definitions, and sanitized configuration templates.

Do not commit:

- Real customer, account, card, payment, identity, or transaction data.
- Secrets, passwords, API keys, private keys, access tokens, or populated `.env` files.
- Terraform state, plans containing sensitive values, local virtual environments, logs, caches, or generated Parquet/warehouse outputs.
- Local run evidence that may contain credentials, personal data, or environment-specific paths.

Git versions **code and metadata**, not the banking data lake. Use the platform's governed storage and data-versioning controls for datasets. Do not introduce Git LFS for raw banking datasets without a separate architecture decision, access model, retention policy, and cost assessment.

## 7. Repository conventions included in this package

- `.gitattributes`: consistent text line endings and binary treatment.
- `.gitmessage`: Conventional Commit subject template.
- `.githooks/`: opt-in local commit, pre-commit, and pre-push checks.
- `.github/PULL_REQUEST_TEMPLATE.md`: standardized review evidence.
- `.github/CODEOWNERS`: initial ownership reference; independent approval is a separate GitHub rule.
- `.github/ISSUE_TEMPLATE/`: structured defect and feature requests.
- `scripts/governance/`: branch creation, policy validation, hook setup, audit, and annotated release-tag helper.
- `src/global_banking_governance/policy.py`: dependency-free naming and commit policy.
- `tests/test_stage17_version_control.py`: automated policy tests.

The hooks are **not activated automatically** by extracting this ZIP. Install them only after reviewing the scripts.

## 8. Initial implementation on this repository

At the time Stage 17 begins, Stage 16 is published on `main` at commit `078e3ec`, and the local branch is synchronized with `origin/main`.

Create the Stage 17 feature branch **before extracting this package**:

```bash
cd ~/projects/global-banking-data-platform
git status --short --branch
git switch main
git pull --ff-only origin main
git switch -c feat/stage-17-version-control
```

The worktree must be clean before switching branches. If `git status` shows changes, stop and inspect them rather than discarding them.

Download this ZIP to Windows Downloads, then extract its contents into the repository root while preserving the folder structure. Do not extract into a nested `GLOBAL_BANKING_STAGE_17...` directory. Review any overwrite prompt carefully; this package is designed to add Stage 17 files and does not replace Stage 16 implementation files.

After extraction:

```bash
cd ~/projects/global-banking-data-platform
source .venv/bin/activate
bash scripts/governance/audit-version-control.sh
python -m unittest discover -s tests -v
python -m compileall -q src/global_banking_governance scripts/governance tests
```

Install the hooks only after reviewing their contents:

```bash
sed -n '1,220p' scripts/governance/install-git-hooks.sh
sed -n '1,220p' .githooks/pre-commit
sed -n '1,220p' .githooks/commit-msg
sed -n '1,220p' .githooks/pre-push
chmod +x .githooks/* scripts/governance/*.sh scripts/governance/check_git_policy.py
bash scripts/governance/install-git-hooks.sh
bash scripts/governance/test-local-hooks.sh
```

The installer changes **local repository Git configuration only**. It sets `core.hooksPath`, the commit message template, and a local setting that blocks direct pushes to `main`. It does not change GitHub settings, credentials, remotes, commits, or database contents.

To create future branches after installation:

```bash
bash scripts/governance/new-work-branch.sh feat/add-payment-reconciliation
```

To run the policy tests directly:

```bash
python -m unittest discover -s tests -p 'test_stage17_version_control.py' -v
```

## 9. GitHub repository settings to apply manually

Open the repository on GitHub and configure a ruleset or branch protection rule targeting `main`:

- Require a pull request before merging.
- Do not allow force pushes or deletion of `main`.
- Require linear history if the chosen merge method supports it.
- Enable squash merging; disable merge commits if the team adopts this as its standard.
- Require conversation resolution before merging where available.
- Add required status checks **after Stage 18 creates and publishes those checks**. Do not invent a required check name before a workflow exists.
- For this solo-maintained learning repository, use zero required approving reviews initially so a self-authored PR can be merged. Increase to one or more independent approvals when collaborators are available.
- Do not enable mandatory code-owner approval until an independent code owner exists.

GitHub settings are not changed by this ZIP. Verify the selected ruleset is active and targets the correct branch. Repository administrators should avoid accidental bypasses of the policy.

## 10. Release tags

Use annotated Semantic Versioning tags only for meaningful, validated platform releases:

- `vMAJOR.MINOR.PATCH`
- Major: incompatible contract or platform change.
- Minor: backward-compatible capability.
- Patch: backward-compatible correction.

Do not tag every stage commit. Tags identify reviewed release points. The helper script checks the tag format, requires a clean worktree and `main`, and creates an annotated local tag; it does not push tags automatically.

## 11. Rollback principles

Prefer a corrective commit or GitHub's revert operation over resetting shared `main`. Do not force-push to repair a shared branch. A source-code revert does not reverse data already written to object storage or PostgreSQL; data rollback and replay require the relevant pipeline recovery procedure and audit evidence.

## 12. Acceptance criteria

Stage 17 is complete when:

- The branch, commit, PR, ownership, and release policies are documented.
- Policy validation tests pass.
- The local hooks install and reject a deliberately invalid test commit subject / protected file path without committing unsafe content.
- A Stage 17 feature branch is pushed and merged into `main` through a pull request.
- `main` is synchronized with `origin/main` after the merge.
- The GitHub `main` ruleset is reviewed and activated, with required checks deferred until Stage 18.
- No secret, real banking data, Terraform state, local artifact, or database volume is included.

## 13. Scope boundary

Stage 17 establishes version-control governance and local enforcement. Stage 18 will implement Continuous Integration and Continuous Delivery, including automated quality gates, build artifacts, and controlled deployment workflows. Stage 17 does not deploy anything to AWS or modify the existing PostgreSQL database.
