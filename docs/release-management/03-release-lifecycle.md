# 03 — Release lifecycle

```text
Merged and tested main commit
            |
            v
     Release candidate
            |
            v
  Readiness evidence collection
            |
            v
   Manifest + artifact digest
            |
            v
 Independent review / approvals
            |
            v
 Annotated version tag on exact SHA
            |
            v
 GitHub Release (draft first)
            |
            v
 Verify assets, digest, notes, SBOM
            |
            v
 Publish / immutable release (if enabled)
            |
            v
       Stage 21 deployment
```

## Lifecycle states

1. **Proposed** — scope, release owner, impact and target version identified.
2. **Candidate** — exact commit and candidate version selected; no production deployment implied.
3. **Validated** — mandatory CI, contract, security, data-quality, performance and UAT gates have evidence.
4. **Approved** — required domain, platform, security and change approvals recorded.
5. **Tagged** — unique annotated tag points to the exact approved commit.
6. **Drafted** — GitHub Release is created as a draft and all intended assets are attached.
7. **Published** — notes and assets are verified; publication is authorized.
8. **Superseded/Withdrawn** — release remains traceable; a corrective release or formal withdrawal is issued. Never silently retag.

## Release cadence

Use a regular release train for normal changes and an expedited but still controlled path for urgent fixes. Release cadence must be based on business risk, compatibility and operational capacity, not on maximizing deployment frequency.

## Release types

- **Major/minor/patch** — selected by compatibility impact under SemVer.
- **Pre-release** — candidate intended for validation; not stable production approval.
- **Hotfix** — urgent corrective release with the same evidence and approval requirements, scaled to incident severity but never skipping security, data integrity or rollback review.
- **Withdrawn** — release will not be deployed; preserve the tag and record the reason.

## Release is not deployment

A GitHub Release makes a version available and identifies it. Stage 21 decides where and how that exact version is deployed. Do not put `terraform apply`, production database migration, or application rollout into Stage 20 publication.
