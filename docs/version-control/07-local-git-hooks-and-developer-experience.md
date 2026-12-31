# 07 — Local Git Hooks and Developer Experience

The committed `.githooks/` directory contains three local safeguards:

| Hook | Trigger | Purpose |
|---|---|---|
| `pre-commit` | Before creating a commit | Reject whitespace errors and common protected/generated file paths |
| `commit-msg` | After message entry | Enforce the Conventional Commit subject format |
| `pre-push` | Before a push | Validate branch naming and optionally block direct pushes to `main` |

Hooks run on the developer's computer and can be bypassed. They are not a security boundary and must not replace server-side branch rules, secret scanning, code review, or CI.

## Install

```bash
bash scripts/governance/install-git-hooks.sh
git config --local --get core.hooksPath
git config --local --get commit.template
git config --local --get gbg.blockDirectMainPush
```

## Uninstall

```bash
bash scripts/governance/uninstall-git-hooks.sh
```

Uninstalling the hooks does not delete committed hook files. It only removes the local configuration installed by this package.
