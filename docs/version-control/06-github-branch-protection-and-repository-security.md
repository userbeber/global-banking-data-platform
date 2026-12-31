# 06 — GitHub Branch Protection and Repository Security

This document is an implementation checklist; the ZIP does not change remote GitHub settings.

## Ruleset targeting `main`

Recommended settings:

- Enforcement: active.
- Target branch: `main`.
- Require pull requests before merging.
- Block force pushes and branch deletion.
- Require linear history if squash-only merge is selected.
- Require conversations to be resolved where supported.
- Permit zero approvals for the solo learning phase; require one or more independent approvals when collaborators become available.
- Do not require status checks until Stage 18 creates named CI checks.
- Restrict bypass permissions and review administrator bypass policy.

## Repository controls

- Keep repository access to named, authorized collaborators.
- Use a credential manager or SSH; never paste tokens into terminal logs or source files.
- Enable available secret scanning / push protection and dependency security alerts where appropriate for the repository and account.
- Revoke exposed credentials promptly and rotate them; deleting a leaked value in a later commit does not remove it from history.
- Review GitHub Actions permissions in Stage 18 before granting write or deployment permissions.

## Verification

After saving the ruleset, confirm it is active, targets `main`, and prevents direct pushes. Test using a small documentation PR. Do not intentionally push secrets to test secret scanning.
