# 07 — Contract testing and CI gates

Every change must pass these gates:

1. Parse schema JSON and check supported schema dialect.
2. Validate positive examples for each supported version.
3. Reject negative examples for missing required fields, invalid types, enum violations and invalid units/ranges.
4. Run producer tests against the registered schema.
5. Run consumer tests against representative old and new payloads.
6. Run the compatibility checker against the previous version and the configured transitive range.
7. Check semantic rules that JSON Schema cannot fully express.
8. Check security classification and prohibited fields.
9. Publish immutable schema artifacts and a change record.

The local script validates a deliberately limited JSON Schema subset using Python's standard library. Before production, replace or supplement it with a standards-compliant validator and the selected schema registry's compatibility API. A CI check must fail closed on invalid data or an unknown compatibility result.
