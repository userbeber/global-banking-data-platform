#!/usr/bin/env bash
# Source this file to configure the isolated local Airflow runtime.
set -euo pipefail

STAGE22_SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export GLOBAL_BANKING_PROJECT_ROOT="$(cd "${STAGE22_SCRIPT_DIR}/../.." && pwd)"
export AIRFLOW_HOME="${GLOBAL_BANKING_PROJECT_ROOT}/artifacts/stage22/airflow-home"
export AIRFLOW__CORE__DAGS_FOLDER="${GLOBAL_BANKING_PROJECT_ROOT}/orchestration/airflow/dags"
export AIRFLOW__CORE__EXECUTOR="LocalExecutor"
export AIRFLOW__CORE__PARALLELISM="1"
export AIRFLOW__CORE__MAX_ACTIVE_TASKS_PER_DAG="1"
export AIRFLOW__CORE__MAX_ACTIVE_RUNS_PER_DAG="1"
export AIRFLOW__CORE__LOAD_EXAMPLES="False"
export AIRFLOW__DAG_PROCESSOR__PARSING_PROCESSES="1"
export AIRFLOW__API__HOST="127.0.0.1"
export AIRFLOW__API__PORT="8080"
export AIRFLOW__API__BASE_URL="http://127.0.0.1:8080"
export GLOBAL_BANKING_PROJECT_PYTHON="${GLOBAL_BANKING_PROJECT_ROOT}/.venv/bin/python"
export GLOBAL_BANKING_AIRFLOW_VENV="${GLOBAL_BANKING_PROJECT_ROOT}/artifacts/stage22/airflow-venv"
export PATH="${GLOBAL_BANKING_AIRFLOW_VENV}/bin:${PATH}"
