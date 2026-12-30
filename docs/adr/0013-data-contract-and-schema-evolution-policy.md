# ADR-0013: Data contract and schema evolution policy

- **Status:** Accepted for the portfolio implementation
- **Date:** 2026-12-30
- **Context:** Banking events are shared by multiple independently deployed producers and consumers. Uncontrolled schema changes can break fraud, AML, payment, finance and reporting workflows.
- **Decision:** Store versioned JSON Schemas in Git for the local proof of concept; require explicit ownership, semantic metadata, compatibility checks and consumer impact analysis. Demonstrate v1-to-v2 additive optional-field evolution. Evaluate a managed schema registry for AWS deployment.
- **Compatibility policy:** Require backward compatibility by default for the shared payment event. Require full/transitive compatibility when mandated by the product tier or registry configuration. Semantic changes are breaking even if structural compatibility passes.
- **Consequences:** Additional schema review and release discipline; reduced risk of uncoordinated producer/consumer breakage. Local scripts are deliberately limited and must be replaced or supplemented by a standards-compliant validator and real registry in production.
- **Rejected alternative:** Allow producers to publish arbitrary JSON without schema governance; rejected because consumers cannot safely evolve independently.
