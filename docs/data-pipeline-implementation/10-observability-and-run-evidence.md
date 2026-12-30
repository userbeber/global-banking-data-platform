# 10 — Observability and Run Evidence

The local implementation emits concise structured console milestones and a JSON run report. It records counts, run ID, source coordinates, output keys, processing duration and quality results.

Production evolution should send logs, metrics and traces to an approved observability platform and map them to Stage 14 SLI definitions: pipeline success, freshness, completeness, validity, processing latency and reconciliation.

A successful local run does not prove production SLO compliance.
