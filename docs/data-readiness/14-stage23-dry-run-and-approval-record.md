# 14 — Stage 23.4 dry-run plan and approval record

## Purpose

Stage 23.4 assembles a read-only dry-run record from existing Stage 23
readiness evidence, Kafka interval candidate evidence and UTC event-date
partition selection.

The record binds the evidence to one policy version, source identity,
Kafka topic, consumer group and half-open UTC interval. It records the
readiness decision, candidate offset ranges, technical date partitions,
decision reasons, warnings and a pending human approval request.

A dry-run record is evidence for review. It is never an execution permit.

## Source isolation

The original `readiness-policy.json` remains unchanged and retains its
existing Stage 16 topic and consumer group.

The additional
`readiness-policy-stage23-synthetic.json` is a separate draft policy
bound to the dedicated synthetic Stage 23 topic and consumer group
defined in `stage23-kafka.json`.

The Stage 23.4 builder must verify that the policy, readiness evidence,
Kafka configuration and Kafka candidate plan describe the same source
system, topic and consumer group. It must also verify that the readiness,
Kafka and partition plans describe the same UTC interval.

A source or interval mismatch fails closed. Evidence from Stage 16 must
never be silently combined with Stage 23 candidate offsets.

Committed-offset alignment at the requested window start is a mandatory
Stage 23 control. The dry-run rejects a policy that sets
`require_committed_offset_at_window_start` to `false`; this safeguard cannot
be weakened by changing the supplied policy document. The builder also
reconstructs the Kafka candidate plan and UTC partition plan and compares
them using strict JSON-value types, so a Boolean cannot substitute for an
integer in derived plan fields.

## Required inputs

The offline builder consumes:

- The Stage 23 synthetic draft readiness policy.
- The local synthetic environment profile.
- The dedicated Stage 23 Kafka configuration.
- A readiness evidence JSON document.
- A read-only Kafka interval candidate-plan JSON document.
- A UTC event-date partition-plan JSON document.

These JSON documents are supplied inputs. The builder does not connect to
Kafka or regenerate metadata.

## Readiness and decision semantics

The dry-run decision is one of:

- `BLOCKED`: source identities or intervals disagree, a safety invariant
  fails, Kafka candidate planning is blocked, or readiness is `NOT_READY`.
- `POLICY_INCOMPLETE`: the inputs are structurally consistent, but the
  policy remains draft or required thresholds and approvals are missing.
- `READY_FOR_APPROVAL`: all supplied evidence passes configured checks and
  the plan may be submitted for human review. This is not execution approval.

The current Stage 23 synthetic policy is deliberately draft. Its allowed
lateness and freshness thresholds remain null until their owners approve
them. Consequently, an otherwise consistent illustrative dry-run should
remain `POLICY_INCOMPLETE`.

## Approval record

Every generated record includes an approval request with:

- `status: PENDING`
- `required_for_execution: true`
- `approval_reference: null`
- `approver_id: null`
- `approved_at_utc: null`

The builder does not manufacture an approver, approval reference or
approval timestamp. A pending approval request does not authorize a run.

The output Draft 2020-12 JSON Schema validates the nested readiness
evaluation, Kafka candidate partitions, UTC event-date partitioning,
reason codes and zero-side-effect declarations. Invalid-evidence and
source-mismatch diagnostic outcomes have separate schema definitions;
they remain blocked and cannot be mistaken for approval.

## Watermark and offset interpretation

The dry-run records the source watermark supplied in readiness evidence.
It must identify that watermark as supplied evidence and must not imply
that Kafka timestamp lookups independently establish source completeness.

Kafka `offsets_for_times` values remain lower-bound candidate offsets.
They do not prove payload-level `occurred_at` inclusion or event-time
completeness where CreateTime values can be out of order.

The UTC `event_date=YYYY-MM-DD` values remain technical UTC calendar-day
partitions. They are not approved banking business dates.

## Safety invariants

Every generated dry-run record must contain:

- `execution_authorized: false`
- `execution_enabled: false`
- `source_watermark_established: false` when relying only on Kafka
  candidate offsets
- zero Kafka records consumed
- no Kafka offset modifications
- zero objects published
- no pipeline execution

The local environment must remain synthetic-only, execution-disabled,
publication-disabled, with both Airflow DAGs paused.

The builder is offline and must not connect to Kafka, PostgreSQL,
SeaweedFS/S3 or Airflow. It must not alter topics, offsets, containers,
volumes, local credentials or existing data.

## Planned implementation artifacts

- `src/global_banking_readiness/dry_run.py` — pure dry-run record builder.
- `scripts/readiness/build-stage23-dry-run.py` — offline JSON CLI.
- `schemas/stage23-dry-run-record.schema.json` — output contract.
- `tests/test_stage23_dry_run.py` — dry-run, source-binding,
  interval-binding, approval and safety tests.

All sample input documents must be explicitly identified as illustrative
synthetic evidence, not live Kafka metadata or an authoritative watermark.
