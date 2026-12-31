# Main Branch Rules and Required CI Checks

## Required check contexts

After the first successful PR workflow run, update the existing `main-branch-governance` ruleset. Add these job contexts as required status checks:

1. `CI / Python tests`
2. `CI / Infrastructure validation`
3. `CI / Dependency audit`

Do not require `CI / Delivery artifact`: it is skipped for PRs and runs only after a successful push to `main`.

## Preserve Stage 17 controls

Keep the existing pull-request requirement, linear history / squash merge policy, force-push protection, branch deletion protection and conversation resolution. Keep the existing solo-maintainer approval setting unless ownership changes.

## Order of operations

1. Merge the workflow implementation PR with the existing Stage 17 ruleset.
2. Confirm the three CI checks run on the PR and on the subsequent main push.
3. Open repository Settings → Rules → Rulesets → `main-branch-governance`.
4. Add the three exact CI check contexts and save the ruleset.
5. Open a small test PR and verify a failed required check prevents merging.

Copy check names from the successful workflow run if a job is renamed; do not guess a renamed context.
