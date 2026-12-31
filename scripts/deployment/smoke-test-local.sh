#!/usr/bin/env bash
# Stop on errors, undefined variables and failed pipeline commands.
set -euo pipefail

# Resolve the repository root relative to this script.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "${REPO_ROOT}"

# Require the existing virtual environment instead of silently installing dependencies.
if [[ -z "${VIRTUAL_ENV:-}" ]]; then
    echo "ERROR: Activate the existing project virtual environment first." >&2
    echo "Use: source .venv/bin/activate" >&2
    exit 1
fi

# Require the existing private local environment file without displaying its contents.
if [[ ! -f "infra/local/.env" ]]; then
    echo "ERROR: infra/local/.env is missing." >&2
    exit 1
fi

# Verify infrastructure readiness before publishing the synthetic event.
bash scripts/deployment/verify-local.sh

# Run the established bounded Stage 16 end-to-end synthetic pipeline demonstration.
bash scripts/pipeline/run-stage16-demo.sh

echo "STAGE 21 APPLICATION SMOKE TEST: PASS"
