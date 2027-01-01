#!/usr/bin/env bash
# Start local Airflow standalone with conservative WSL2 resource and network settings.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
source "${SCRIPT_DIR}/airflow-env.sh"
AIRFLOW_BIN="${GLOBAL_BANKING_AIRFLOW_VENV}/bin/airflow"

if [[ ! -x "${AIRFLOW_BIN}" ]]; then
    echo "ERROR: Airflow is not installed. Run scripts/orchestration/install-airflow.sh first." >&2
    exit 1
fi
if [[ ! -x "${GLOBAL_BANKING_PROJECT_PYTHON}" ]]; then
    echo "ERROR: Existing project .venv is missing. Activate/repair it before starting Airflow." >&2
    exit 1
fi

AVAILABLE_MB="$(awk '/MemAvailable:/ {print int($2 / 1024)}' /proc/meminfo)"
MIN_AVAILABLE_MB="${STAGE22_MIN_AVAILABLE_MB:-4096}"
if (( AVAILABLE_MB < MIN_AVAILABLE_MB )); then
    echo "ERROR: WSL reports ${AVAILABLE_MB} MiB available; Stage 22 requires at least ${MIN_AVAILABLE_MB} MiB." >&2
    echo "This is a conservative project guardrail. Do not bypass it; review Docker/WSL memory first." >&2
    exit 1
fi

# Refuse to take over an existing listener on the local Airflow UI port.
if ! python3 - <<'PY'
import socket
sock = socket.socket()
try:
    sock.bind(("127.0.0.1", 8080))
except OSError:
    raise SystemExit(1)
finally:
    sock.close()
PY
then
    echo "ERROR: 127.0.0.1:8080 is already in use. Identify its owner before proceeding." >&2
    exit 1
fi

# Verify the current Stage 15 services and private-file permissions before startup.
"${GLOBAL_BANKING_PROJECT_PYTHON}" "${REPO_ROOT}/scripts/orchestration/preflight.py"

INSTALLED_VERSION="$("${AIRFLOW_BIN}" version | tail -n 1 | tr -d '\r')"
if [[ "${INSTALLED_VERSION}" != "3.4.1" ]]; then
    echo "ERROR: Expected Airflow 3.4.1; found ${INSTALLED_VERSION}." >&2
    exit 1
fi

mkdir -p "${AIRFLOW_HOME}"
chmod 700 "${REPO_ROOT}/artifacts/stage22" "${AIRFLOW_HOME}"
echo "Starting Airflow ${INSTALLED_VERSION} on 127.0.0.1:8080 with LocalExecutor parallelism=1."
echo "Keep this terminal open. Stop Airflow with Ctrl+C in this terminal."
exec "${AIRFLOW_BIN}" standalone
