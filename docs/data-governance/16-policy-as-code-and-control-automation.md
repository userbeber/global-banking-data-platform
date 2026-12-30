# 16 — Policy as Code and Control Automation

## Automation candidates

- Required metadata and ownership checks in pull requests.
- Schema compatibility checks using Stage 12 validation.
- Classification and retention metadata validation.
- Secret scanning and dependency/security checks.
- Data contract and quality tests before publication.
- Infrastructure policy checks for encryption, public exposure, tags and least privilege.
- Pipeline alert/runbook metadata completeness checks.
- Cost tags, budgets and resource limits.

## Control implementation record

Each control should have a stable ID, risk addressed, policy statement, scope, owner, enforcement point, test, expected result, evidence, exception path and review frequency.

## Fail-open versus fail-closed

Critical controls must fail closed where technically and operationally safe (for example, reject unauthorized access or incompatible schema). For availability-sensitive dependencies, define an approved safe-degraded behavior rather than silently bypassing control.

## Evidence

Store test result, policy version, code revision, execution identity, timestamp and affected asset. Evidence must not contain secrets or unnecessary personal data.

## Limits

Policy automation supports governance but does not replace accountable human approvals, legal interpretation, threat modeling or independent assurance.
