# 08 — Schema Registry architecture

## Target

Use a centrally governed schema registry integrated with Kafka producers and consumers. The registry stores immutable schema versions, subject/contract identity, compatibility mode, metadata and audit history. Producers register or resolve the approved schema before publishing; consumers resolve the writer schema and deserialize safely.

## Local demonstration

The repository stores JSON Schema files in Git and validates sample events through Python scripts. There is no running Schema Registry service in this stage. This keeps the local environment lightweight and avoids claiming that file-based validation is a registry.

## AWS reference

Evaluate AWS Glue Schema Registry for the AWS target, including supported formats, compatibility configuration, IAM permissions, encryption, regional placement, auditability and integration fit with the selected Kafka/streaming service. Confirm current feature support and exact configuration during the AWS deployment design; do not assume local files reproduce managed registry behavior.

## Registry controls

- Separate development, test and production namespaces or subjects.
- Restrict schema registration to producer release identities.
- Restrict compatibility-mode changes to governance-approved administrators.
- Log schema registration, deletion, compatibility and permission changes.
- Prohibit destructive schema deletion while retained data or active consumers depend on it.
