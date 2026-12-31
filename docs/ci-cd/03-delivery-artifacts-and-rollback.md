# Delivery Artifacts and Rollback

## Artifact contents

The main-branch delivery job creates:

- `global-banking-data-platform-main-<short-sha>.zip` containing the committed repository tree and `BUILD-MANIFEST.txt`.
- A matching `.sha256` sidecar with the archive checksum.
- A `.manifest.txt` sidecar repeating revision metadata and checksum.

The Actions artifact name includes the full commit SHA. Retention is 14 days.

## Integrity check

After downloading an artifact from its Actions run, verify it before extraction:

```bash
# Verify the source ZIP against its checksum sidecar.
sha256sum -c global-banking-data-platform-main-<short-sha>.zip.sha256

# Inspect archive contents without extracting them.
unzip -l global-banking-data-platform-main-<short-sha>.zip
```

Extract a source bundle into a new inspection directory. Do not overwrite a working repository with a downloaded build artifact.

## Rollback

No runtime services or data are modified by this workflow. If an artifact is malformed, retain the previous known-good `main` commit and correct the build script through a PR. If CI configuration is defective, revert the Stage 18 workflow commit through a new PR or temporarily disable the affected workflow as an emergency measure.

The source artifact is not a formal release. Release tagging, notes and approvals are Stage 20; environment deployment and runtime rollback are Stage 21.
