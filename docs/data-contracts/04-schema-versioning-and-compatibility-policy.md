# 04 — Schema versioning and compatibility policy

## Versioning

- Patch: documentation or validator clarification with no payload-shape change.
- Minor: additive optional field or additive enum value where the registered compatibility mode permits it.
- Major: incompatible field removal, rename, required-field addition, narrowing of accepted values or semantic change.

The event payload carries `schema_version`; registry identity/version remains authoritative. The payload field must not be treated as a substitute for registry metadata.

## Compatibility modes

- **Backward:** the new consumer schema can read records written under the previous schema.
- **Forward:** consumers using the previous schema can read records written under the new schema.
- **Full:** both backward and forward compatibility are required.
- **Transitive:** compatibility is checked against all relevant prior versions, not only the immediate predecessor.

For this project, the additive v1-to-v2 change adds optional `payment_rail` and `correlation_id`; all v1 required fields retain names and types. The example schemas allow additional properties, enabling older consumers that ignore unknown fields to continue operating. Real registry compatibility must be tested using the selected registry and serializer.

## Breaking changes

Create a new major contract, publish a migration guide, support a controlled dual-read/dual-write or parallel-topic period where required, migrate registered consumers, measure old-version traffic, and retire the old version only after owner approval and zero unapproved active consumers.
