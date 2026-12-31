# 10 — Version-Control Audit and Operations

## Evidence to retain

- PR title, description, source and target branch, review record, and merge commit / squash commit.
- CI test run reference once Stage 18 is implemented.
- Release tag and release notes for approved releases.
- ADR changes when the platform's design direction changes.

## Routine checks

```bash
git status --short --branch
git log --oneline --decorate -n 10
git diff --check
git diff --cached --check
bash scripts/governance/audit-version-control.sh
python -m unittest discover -s tests -v
```

## Incident response for exposed secrets

1. Revoke or rotate the affected credential immediately.
2. Identify systems, accounts, and data accessible with that credential.
3. Review provider audit logs.
4. Notify the responsible security owner under the applicable incident procedure.
5. Remove the secret from current source and prevent recurrence.
6. Coordinate history cleanup only after rotation and incident review; never assume deleting the latest file is sufficient.
