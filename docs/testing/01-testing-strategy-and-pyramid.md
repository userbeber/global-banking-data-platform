# 01 — Testing Strategy and Pyramid

## Principle

A successful execution is not proof of correctness. Every test must state the requirement or invariant it verifies, the controlled input, the expected result, and the evidence produced.

## Testing pyramid for this repository

1. **Unit:** contract helper, amount normalization, aggregate behavior, source-key functions and settings safety.
2. **Contract:** v1/v2 JSON Schema positive and negative examples and compatibility rules.
3. **Integration:** DuckDB transformation plus physical Parquet readback; optionally Kafka and SeaweedFS.
4. **End-to-end:** bounded synthetic payment event from publish through Bronze, Quarantine (when invalid), Silver, Gold and manifest.
5. **Acceptance:** a bank-domain owner reviews reconciled outputs using the UAT template.

Cross-cutting tests cover data quality, security, regression, performance and resilience. They are not all placed in one giant pull-request test because execution cost and environment dependencies differ.

## Execution lanes

| Lane | Execution | Typical content |
|---|---|---|
| Fast PR lane | Every PR and main push | Unit, schema, deterministic data-quality, regression and static checks |
| Local integration lane | Explicit developer action | Existing Redpanda/SeaweedFS and end-to-end demo |
| Benchmark lane | Explicit developer action | Bounded synthetic load, repeatable runs, measurement report |
| Business acceptance lane | Controlled review | UAT scenarios, owner decision and recorded exceptions |
| Future production lanes | Not implemented here | Distributed Spark, orchestration, cloud IAM, DR and production-scale tests |

A test can pass only the specific claim within its documented boundary. Never report an unrun lane as passed.
