# 12 — Testing Operations and Troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Patch helper refuses to run | Source differs from expected Stage 18 baseline or patch partially applied | Stop; inspect both files and compare with the helper's expected anchors. Do not force edits. |
| Golden aggregate test fails | Transformation or business calculation changed | Inspect input IDs, currency grouping and minor-unit totals; do not just update expected values. |
| Duplicate ID test unexpectedly passes | Uniqueness guard is missing or applied after Gold aggregation | Inspect the `silver_payment_events` duplicate query and the guard location. |
| Secret redaction test fails | Settings repr includes a credential field | Ensure both credential fields use `field(repr=False)` and never print settings values. |
| Stage18 test suite fails after package application | A regression has been introduced or dependency/environment differs | Run focused Stage19 tests first, then full local CI; preserve failing output. |
| Optional integration check fails | A local service is not running or config is invalid | Inspect health/logs without deleting volumes; run only after confirming service names and local config. |
| Benchmark is slow or memory-heavy | Workload is too large for current WSL allocation | Stop the benchmark and retry with a smaller row count. |

Never paste the contents of `infra/local/.env`, private keys, or credential-bearing logs into a ticket or chat.
