# 02 — Branching and Merge Strategy

## Selected model: short-lived trunk-based development

`main` is the integration branch. Each task is implemented on a short-lived branch created from the latest `origin/main`; completed work returns through a pull request.

```text
origin/main ──●────●────────────●────●── main
               \              /
                ●──●──────────●      feat/example
                   PR + review + squash merge
```

## Rules

- Keep branches focused on one feature, fix, documentation task, or maintenance activity.
- Keep branches short-lived; synchronize with `main` before opening or updating a PR.
- Do not create a long-lived `develop` branch for this project.
- Do not commit directly to `main` after Stage 17 governance is activated.
- Do not force-push shared branches. If a branch has already been shared, coordinate before rewriting it.
- Delete merged feature branches after confirming the PR is merged.

## Workflow commands

```bash
git switch main
git pull --ff-only origin main
git switch -c feat/short-descriptive-name
# edit files and run tests
git add <specific-files>
git commit
git push -u origin feat/short-descriptive-name
```

Open a PR on GitHub from the feature branch to `main`. After squash merge:

```bash
git switch main
git pull --ff-only origin main
git branch -d feat/short-descriptive-name
```

Never use `git reset --hard` or `git push --force` as a routine synchronization method.
