#!/usr/bin/env bash
set -euo pipefail

# Resolve the repository root and run every Stage 18 check from that directory.
REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "ERROR: run this script inside the Git repository." >&2
    exit 1
}
cd "$REPO_ROOT"

# Ensure application dependencies required by the current platform tests are installed.
python -m pip install -r requirements-stage-16.txt

# Install the exact dependency-audit version used by GitHub Actions when needed.
if ! python -c 'from importlib.metadata import version; assert version("pip-audit") == "2.10.1"' >/dev/null 2>&1; then
    python -m pip install pip-audit==2.10.1
fi

# Run all current unit tests, including Stage 18 artifact-safety tests.
python -m unittest discover -s tests -v

# Compile all application modules and operational scripts.
python -m compileall -q src scripts tests

# Run the Stage 17 governance checks on the current named branch.
bash scripts/governance/audit-version-control.sh

# Validate Compose syntax without starting or recreating local containers.
docker compose -f infra/local/compose.yaml config --quiet

# Validate Terraform formatting without modifying files.
terraform -chdir=infra/terraform/aws-reference fmt -check -recursive

# Initialize only the AWS provider schema; do not configure a backend or credentials.
terraform -chdir=infra/terraform/aws-reference init -backend=false -input=false -lockfile=readonly

# Validate the Terraform configuration without creating AWS resources.
terraform -chdir=infra/terraform/aws-reference validate -no-color

# Audit the exact pinned application dependencies for known vulnerabilities.
pip-audit -r requirements-stage-16.txt

# Check whitespace in the current local diff.
git diff --check
git diff --cached --check

echo "STAGE 18 LOCAL CI CHECKS: PASS"
