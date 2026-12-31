# 06 — Git tags and GitHub Releases

## Git tag versus GitHub Release

A Git tag identifies an exact point in repository history. A GitHub Release is the human-facing distribution record associated with a tag and can contain notes and assets. Neither one is a deployment.

## Controlled procedure (future use after Stage 20 is merged)

1. Fetch and fast-forward local `main`; confirm clean working tree and equality with `origin/main`.
2. Run the full required CI and release-specific validation against the exact commit.
3. Complete the release manifest; verify all gates and approvals.
4. Select a unique SemVer version. Confirm the tag does not already exist locally or remotely.
5. Create an annotated tag on the approved commit. Use a signed annotated tag when signing is configured and required.
6. Push the tag only after approval. Never use `--force` for a release tag.
7. Create a GitHub Release as a draft, attach all assets and notes, verify the target commit and SHA-256 checksums.
8. Publish only after the release owner confirms the record. Enable immutable releases in repository settings when available and approved by governance. If enabled, prepare the draft and attach all assets before publication.
9. Record the URL, tag, commit, asset digests and publication timestamp in the change/release record.
10. Stage 21 deploys the exact approved release artifact; it must not rebuild a different artifact from moving `main`.

## Example commands — documentation only

These commands are intentionally not run by the Stage 20 installer. Substitute the approved version and use them only after all release approvals:

```bash
# Fetch current refs before release planning.
git fetch origin --prune

# Confirm release starts from protected main.
git switch main
git pull --ff-only origin main

# Create an annotated tag on the approved commit after signoff.
git tag -a v1.2.3 -m "Global Banking Data Platform v1.2.3"

# Push the tag after explicit release authorization.
git push origin v1.2.3
```

Do not run the example above during Stage 20 implementation. The sample version is illustrative and must not be treated as the project's chosen release number.

## Draft and immutable release behavior

If repository immutable releases are enabled, create the release as a draft, attach all final assets, verify them, and only then publish. After publication, do not replace the tag or assets. Check the repository's actual settings; do not assume immutability is enabled.
