#!/usr/bin/env bash
# Append the Stage 23.4 implementation to PACKAGE_INDEX.md.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
INDEX_FILE="${REPO_ROOT}/PACKAGE_INDEX.md"

if [[ ! -f "${INDEX_FILE}" ]]; then
    echo "ERROR: PACKAGE_INDEX.md not found." >&2
    exit 1
fi

HEADING="### Stage 23.4 — Dry-run plan and approval record"

if grep -Fq "${HEADING}" "${INDEX_FILE}"; then
    echo "PASS: Stage 23.4 is already present in PACKAGE_INDEX.md"
    exit 0
fi

cat >> "${INDEX_FILE}" <<'ENTRY'

### Stage 23.4 — Dry-run plan and approval record
- `config/data-readiness/readiness-policy-stage23-synthetic.json` — isolated Stage 23 synthetic draft policy; Stage 16 policy remains unchanged.
- `src/global_banking_readiness/dry_run.py` and `scripts/readiness/build-stage23-dry-run.py` — offline evidence composition, source/interval binding, input fingerprints and dry-run decisions.
- `schemas/stage23-dry-run-record.schema.json` — strict Draft 2020-12 output contract for nested readiness, Kafka candidate and UTC partition structures, with non-authorization, pending-approval and zero-side-effect constraints.
- `tests/test_stage23_dry_run.py` — source isolation, mandatory offset alignment, strict JSON type comparison, nested-schema validation, tamper detection, approval-gate and safety regression tests.
- `examples/stage23-dry-run/` — illustrative synthetic inputs, historical snapshots and the canonical final dry-run report.
- `docs/data-readiness/14-stage23-dry-run-and-approval-record.md` — design, decision semantics, strict validation, approval boundary and operational safety.
- `scripts/readiness/update-stage23-4-package-index.sh` — idempotent package-index updater.
- Boundary: offline evidence composition only. Human approval remains pending; no Kafka records are consumed, no offsets are modified, no objects are published and no pipeline is executed.
ENTRY

echo "PASS: Added Stage 23.4 to PACKAGE_INDEX.md"
