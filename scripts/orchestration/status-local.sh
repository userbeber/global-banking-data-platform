#!/usr/bin/env bash
# Display local Airflow status without exposing the generated admin password.
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "${SCRIPT_DIR}/airflow-env.sh"
AIRFLOW_BIN="${GLOBAL_BANKING_AIRFLOW_VENV}/bin/airflow"

if [[ ! -x "${AIRFLOW_BIN}" ]]; then
    echo "Airflow is not installed."
    exit 1
fi
"${AIRFLOW_BIN}" version
if python3 - <<'PY'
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
    echo "PASS: Airflow API/UI port accepts a loopback TCP connection at 127.0.0.1:8080"
else
    echo "INFO: Airflow is not listening on 127.0.0.1:8080"
fi
