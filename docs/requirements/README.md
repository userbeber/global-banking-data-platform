# Requirements documentation index

| Document | Purpose |
|---|---|
| 01 Requirements engineering strategy | Defines taxonomy, IDs, priorities, ownership and lifecycle. |
| 02 Functional requirements | Describes required business and platform behaviors. |
| 03 Non-functional requirements | Defines measurable quality attributes and proposed targets. |
| 04 Data requirements and quality | Defines data semantics, controls, quality and lifecycle. |
| 05 Integration, API and event requirements | Defines supported ingestion and interface behaviors. |
| 06 Security, privacy and compliance | Defines protective controls and evidence expectations. |
| 07 Operational and recovery requirements | Defines operating, monitoring and recovery expectations. |
| 08 Requirements traceability matrix | Connects goals, KPIs, products, requirements and tests. |
| 09 Acceptance and verification plan | Explains how requirements are proven. |
| 10 Requirements change control | Controls baseline changes and downstream impact. |

## Requirement ID conventions

- `FR-NNN`: functional requirement.
- `NFR-NNN`: non-functional requirement.
- `DR-NNN`: data requirement.
- `IR-NNN`: integration requirement.
- `SEC-NNN`: security, privacy or compliance-control requirement.
- `OPS-NNN`: operations and recovery requirement.
- `AC-NNN`: acceptance criterion or release gate.

IDs are stable identifiers. Do not reuse a retired ID. Record status changes and superseding IDs in the requirements change log.

## Priority convention

- **Must:** required for the stated release scope; failure blocks acceptance.
- **Should:** important; omission requires a documented owner-approved exception.
- **Could:** useful enhancement; does not block the release.
- **Won't (this release):** explicitly excluded from the current baseline.

Priority is not the same as implementation sequence. Security and data-protection controls cannot be downgraded simply because implementation is difficult.

## Status convention

Use `Proposed`, `Under review`, `Approved`, `Implemented`, `Verified`, `Deferred`, `Rejected` or `Retired`. A requirement is not `Verified` merely because code exists: evidence from the specified test or review must be linked.
