#!/usr/bin/env bash
# Trigger one explicitly requested synthetic-data Airflow smoke DAG run.
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "${SCRIPT_DIR}/airflow-env.sh"
AIRFLOW_BIN="${GLOBAL_BANKING_AIRFLOW_VENV}/bin/airflow"

if [[ ! -x "${AIRFLOW_BIN}" ]]; then
    echo "ERROR: Airflow is not installed." >&2
    exit 1
fi
if ! python3 - <<'PY'
import socket
sock = socket.socket()
try:
    sock.settimeout(2)
    sock.connect(("127.0.0.1", 8080))
except OSError:
    raise SystemExit(1)
finally:
    sock.close()
PY
then
    echo "ERROR: Start Airflow first with scripts/orchestration/start-local.sh." >&2
    exit 1
fi

# This DAG publishes one synthetic fixture; it is manual-only and has no publish retry.
exec "${AIRFLOW_BIN}" dags trigger global_banking_payment_smoke \
    --conf '{"max_messages":1,"idle_timeout_seconds":20}'
