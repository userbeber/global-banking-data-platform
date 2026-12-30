# 04 — Metadata Architecture and Data Catalog

## Metadata layers

1. **Business metadata:** business name, purpose, domain, owner, steward, glossary terms, criticality and permitted use.
2. **Technical metadata:** schemas, columns, types, partitions, formats, constraints, table locations and contract versions.
3. **Operational metadata:** job owner, schedule, run status, run duration, row counts, freshness, incidents and cost.
4. **Governance metadata:** classification, retention, residency, access policy, approval, legal hold and policy version.
5. **Lineage metadata:** source-to-target relationships, transformations, code version and consumer dependencies.

## Catalog capabilities

The logical catalog must support search, ownership, glossary, schema discovery, classification tags, lineage, quality status, access request route, change history and certification status. Repository CSV/Markdown registers are the initial project evidence; they are not a substitute for an enterprise catalog at production scale.

## Metadata ingestion

Capture metadata from source onboarding, Stage 12 contracts, pipeline definitions, transformation code, storage objects and product publication. Prefer automated extraction for technical lineage; require stewards to curate business meaning and sensitive classifications.

## Metadata quality

Metadata must itself be governed. Required fields include stable asset ID, name, domain, owner role, steward role, description, classification, lifecycle state, last reviewed date and source of truth. Flag stale ownership and undocumented assets.

## AWS-compatible mapping

Future options include Glue Data Catalog for technical cataloging, Lake Formation for governed lake access, IAM for identity permissions, CloudTrail for audit events and CloudWatch for operational telemetry. These are candidate mappings only; selection and configuration occur in later stages.
