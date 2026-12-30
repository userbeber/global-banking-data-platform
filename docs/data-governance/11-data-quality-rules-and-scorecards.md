# 11 — Quality Rules, Scorecards and Threshold Governance

## Rule lifecycle

Propose → steward review → domain owner approval → implementation → test against representative fixtures → release → monitor → review → retire.

## Threshold governance

Thresholds must be evidence-based and approved by product/domain owners. Stage 7 provides service reliability targets; quality thresholds are separate business controls but may contribute to product SLOs. Never silently change agreed thresholds in code.

## Scorecard layout

Show product, asset, period, rule ID, dimension, numerator, denominator, result, threshold, severity, trend, owner and open incident reference. Include both counts and percentages where meaningful.

## Critical versus warning

A critical failure (such as invalid payment identity, unbalanced ledger control or missing mandatory reporting field) blocks publication or triggers a formally approved safe-state response. A warning may permit publication with disclosure only if approved by the product owner and risk policy.

## Anti-patterns

Do not measure only row counts, hide quarantined rows, average away critical failures, compare currencies without conversion rules or treat source arrival as business completeness.
