# 14 — Senior Data Engineer interview explanation

**Question: How do you prevent schema changes from breaking downstream banking pipelines?**

I treat a data contract as a governed producer-consumer agreement, not just a schema file. It contains technical structure, business meaning, ownership, quality rules, privacy classification, delivery expectations and lifecycle. Producers register immutable versions. CI validates sample payloads, producer/consumer tests and compatibility against the prior version. Additive optional fields can be released under the approved compatibility mode; required-field additions, renames, type changes or semantic changes require a major migration. I inventory consumers, publish a migration guide, operate a coexistence window, monitor old-version traffic and retire only with explicit owner approval. Invalid events are quarantined with redacted diagnostics and replayed after remediation.

**Trade-off:** Strict validation catches defects early but can reduce availability if producer deployments are not coordinated. I therefore combine fail-closed schema/semantic checks at governed boundaries with quarantine, replay and backward-compatible evolution. I never claim a local JSON validator is a production Schema Registry.
