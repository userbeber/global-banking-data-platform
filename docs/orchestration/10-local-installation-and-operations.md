# 10 — Local installation and operations

## Install

Run `bash scripts/orchestration/install-airflow.sh`. The script requires `python3.14`, creates `artifacts/stage22/airflow-venv/`, and installs `apache-airflow==3.4.1` with the official Python 3.14 constraints file. It never installs into `.venv`.

## Validate

Run `bash scripts/orchestration/validate-local.sh`. This checks the Airflow version, the Stage 16 project Python, local preflight and DAG import/list commands. It does not start Airflow.

## Start

Run `bash scripts/orchestration/start-local.sh`. It applies loopback binding and the one-slot resource profile, then runs `airflow standalone` in the foreground. Keep the terminal open. Open `http://127.0.0.1:8080` and use the generated admin password printed only on first initialization.

## Smoke DAG

With Airflow still running, open a second WSL terminal and run `bash scripts/orchestration/trigger-smoke.sh`. Inspect `global_banking_payment_smoke` in the UI. This publishes one new synthetic fixture and adds another test run to the existing topic/object store.

## Stop

Press `Ctrl+C` in the terminal running `start-local.sh`. Do not kill arbitrary Python processes or delete the Airflow home; it contains local metadata and evidence.
