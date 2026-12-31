# 12 — Traceability, evidence and audit

Maintain this chain for every release:

```text
Business requirement / change request
                 |
                 v
              Issue
                 |
                 v
        Feature / hotfix branch
                 |
                 v
               Commit
                 |
                 v
          Pull Request + review
                 |
                 v
             CI evidence
                 |
                 v
       Artifact + SHA-256 digest
                 |
                 v
       Manifest + approvals
                 |
                 v
        Annotated Git tag
                 |
                 v
          GitHub Release
                 |
                 v
        Stage 21 deployment
                 |
                 v
      Environment + deployment ID
```

Store release records and evidence in an access-controlled location with retention aligned to organizational requirements. Keep links/IDs in the manifest instead of copying large logs. Preserve the release manifest, checksums, approvals, test reports and deployment record together.

For a later incident, an operator should be able to answer: which release is deployed, exact commit and artifact digest, which contracts/schemas/DQ rules were active, who approved it, what changed, which tests ran, which consumers were affected, and which prior release/recovery procedure is known-good.
