# 11 — Stage 17 Acceptance and Evidence

| ID | Acceptance condition | Evidence |
|---|---|---|
| VC-01 | Branch naming policy is defined and validated | Policy tests and branch script |
| VC-02 | Conventional Commit policy is defined and validated | Policy tests and commit-msg hook |
| VC-03 | PR template and CODEOWNERS are present | Repository files |
| VC-04 | Local hooks install with repository-local configuration | Installer output and `git config --local` |
| VC-05 | Protected local file paths are rejected from commits | Controlled negative hook test; no unsafe commit created |
| VC-06 | Short-lived feature branch is merged through PR | GitHub PR record |
| VC-07 | `main` ruleset is active | GitHub settings verification |
| VC-08 | Stage 17 changes are merged and remote synchronized | `git status --short --branch` |
| VC-09 | No real banking data, secrets, state, or outputs are tracked | Staged-file audit and `git ls-files` review |
| VC-10 | All project tests and compilation pass | Terminal test output |

Stage 17 cannot claim completion solely because local files exist. PR merge and remote ruleset verification are required operational evidence.
