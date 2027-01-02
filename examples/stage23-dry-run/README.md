# Stage 23.4 illustrative synthetic inputs

These three JSON files are generated from in-memory synthetic values using
the existing offline Python planners.

They are NOT:
- live Kafka metadata;
- live consumer-group offsets;
- proof of source completeness;
- authoritative source-watermark evidence;
- approval to consume or publish data.

The Kafka candidate offsets are illustrative lower-bound candidates only.
The readiness watermark is a supplied example value and has not been
independently verified.

The sample is designed to demonstrate that a structurally consistent dry-run
can still return POLICY_INCOMPLETE while the checked-in policy is draft and
its thresholds and owners remain unapproved.

## Canonical Stage 23.4 report

`dry-run-record.stage23-4-final.synthetic.json` is the canonical synthetic
report generated with the final Stage 23.4 builder and strengthened
Draft 2020-12 schema.

It is expected to return `POLICY_INCOMPLETE`, with approval `PENDING`,
execution disabled, no decision reasons, unique warnings and zero declared
side effects. This is the correct outcome while the checked-in policy remains
draft and its thresholds, owners and approvals are not formally established.

Other `dry-run-record*.json` files are earlier illustrative snapshots.
Use the canonical report above when reviewing the final Stage 23.4 example.
