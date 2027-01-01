# 03 — DAG design and task boundaries

## Batch DAG

`global_banking_payment_pipeline` has five tasks:

1. `preflight`: read-only checks for the project Python, private local env-file permissions, Docker access, expected Redpanda/SeaweedFS ownership and mounts.
2. `ensure_payment_topic`: runs the idempotent Stage 16 topic preparation script.
3. `wait_for_uncommitted_messages`: a reschedule sensor checks the existing consumer group's committed offset against partition high/low watermarks. It does not consume or commit records.
4. `run_bounded_payment_batch`: invokes `run_payment_pipeline.py` with validated `max_messages` and idle timeout parameters.
5. `verify_latest_pipeline_outputs`: invokes the existing read-only output verifier.

## Manual smoke DAG

`global_banking_payment_smoke` adds an explicit `publish_synthetic_fixture` task before the pipeline. It is manual-only and paused when first created. Publishing a fixture is a side effect; its retries are disabled to prevent an automatic duplicate publish after an uncertain broker acknowledgement.

## Why keep tasks separate?

Separate task boundaries make ownership, retry policy, timing and failure evidence explicit. They also make it possible to reuse the Stage 16 commands outside the scheduler.
