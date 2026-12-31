# 13 — Senior Data Engineer Interview Narrative

**Question:** How do you prove that a banking data platform is correct, not merely that its jobs run?

**Model answer:**

I start from requirements and measurable acceptance criteria. I use fast unit tests for business logic and transformations, contract tests for producer/consumer compatibility, and golden datasets for deterministic financial results. For payment data, I validate event uniqueness, required attributes, currency semantics and exact integer minor-unit totals. Duplicate event IDs and negative amounts must fail before curated Gold output is published; I do not rely on a successful job status or `COUNT(DISTINCT)` to repair a duplicated monetary sum.

I then validate integration boundaries such as Kafka to object storage and physical Parquet readback. I test security negatively, including that unauthorized or malformed cases are blocked and that credentials are not exposed through configuration diagnostics. I exercise replay and failure behavior using source coordinates, and I keep production defects as regression tests. Performance tests use documented, representative workloads and approved SLOs; a laptop benchmark is not presented as production capacity. Finally, business owners perform UAT against named criteria. I publish test data version, environment, commit, expected and actual outputs, test result, exceptions and evidence. A green pipeline is one piece of evidence, not the release decision by itself.

**Senior-level distinction:** Testing is continuous risk reduction, not a guarantee that every possible defect is impossible. Results must be tied to scope, environment and accountable acceptance.
