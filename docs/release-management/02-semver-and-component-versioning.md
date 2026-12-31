# 02 — Semantic Versioning and component versioning

## SemVer 2.0.0

For an artifact with a defined public compatibility contract, use `MAJOR.MINOR.PATCH`:

- **MAJOR**: incompatible public API/contract change.
- **MINOR**: backward-compatible functionality addition or deprecation.
- **PATCH**: backward-compatible bug fix.

Examples: `1.0.0`, `1.2.0`, `1.2.1`, `2.0.0`.

Pre-release identifiers communicate that a version is not yet stable: `1.3.0-alpha.1`, `1.3.0-beta.2`, `1.3.0-rc.1`. A pre-release has lower precedence than the corresponding normal release. Build metadata such as `+build.42` does not affect precedence.

Numeric core components and numeric pre-release identifiers must not contain leading zeroes. Released contents are immutable: any change requires a new version.

## Initial-development policy

SemVer defines `0.y.z` as initial development, where the public API is not yet stable. This repository is still an educational proof of concept. A version such as `0.1.0-rc.1` is an example candidate identifier, not an assertion that the current repository has been approved for release. Do not tag it during Stage 20 implementation.

Before a production `1.0.0`, explicitly document the supported public interfaces and compatibility guarantees.

## Version components independently

Do not overload the platform release number to hide independent component changes. Track these separately in the manifest:

| Component | Example identifier | Versioning consideration |
|---|---|---|
| Platform application | `0.1.0` | Platform API and executable behavior. |
| Payment pipeline | `1.2.0` | Transformation, processing and operational contract. |
| Payment data contract | `2.0.0` | Breaking consumer/schema compatibility. |
| Physical schema | `payment-event-v4` | Schema evolution and migration. |
| Infrastructure | `0.3.1` | Terraform module/configuration version. |
| Data-quality rules | `5.1.0` | Rule behavior and threshold changes. |
| ML model | model registry ID/version | Model artifact and feature compatibility. |

The values above are illustrative only. Use the actual repository's declared versions when building a real release manifest. If a component is not versioned, record `not_versioned` with an explanation rather than inventing a number.

## Breaking data-contract change

A breaking schema or contract change requires a new major contract version, an identified consumer inventory, compatibility test results, a migration/dual-read or dual-write strategy where appropriate, and an agreed deprecation window. A platform release may remain a patch or minor version only if its own public compatibility contract remains backward compatible; component versions remain explicit.

## Version comparison

Never compare versions as strings (`1.10.0` is greater than `1.9.0`, even though lexical string comparison can mislead). The Stage 20 helper validates SemVer syntax; version-selection and release approval still require human review.
