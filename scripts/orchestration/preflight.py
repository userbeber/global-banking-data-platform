#!/usr/bin/env python3
"""Read-only local preflight for Airflow tasks; never prints environment values."""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
EXPECTED_PROJECT = "global-banking-local-infrastructure"


def run(command: list[str]) -> str:
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"Command failed ({result.returncode}): {' '.join(command)}")
    return result.stdout.strip()


def main() -> int:
    failures: list[str] = []
    env_file = ROOT / "infra/local/.env"
    if not env_file.is_file():
        failures.append("infra/local/.env is missing")
    else:
        mode = stat.S_IMODE(env_file.stat().st_mode)
        if mode & 0o077 or not (mode & stat.S_IRUSR):
            failures.append("infra/local/.env must be owner-readable and inaccessible to group/others")
        else:
            print("PASS: private local env-file permissions")

    project_python = ROOT / ".venv/bin/python"
    if not project_python.is_file():
        failures.append("existing project .venv/bin/python is missing")
    else:
        print("PASS: existing project Python runtime exists")

    if shutil.which("docker") is None:
        failures.append("Docker CLI is unavailable")
    else:
        try:
            run(["docker", "info", "--format", "{{.ServerVersion}}"])
            print("PASS: Docker Engine reachable")
        except RuntimeError as exc:
            failures.append(str(exc))

    checks = [
        ("gbg-redpanda", "redpanda", "/var/lib/redpanda/data", "gbg-redpanda-data"),
        ("gbg-seaweedfs", "seaweedfs", "/data", "gbg-seaweedfs-data"),
    ]
    for name, service, mount_path, volume in checks:
        try:
            metadata = run([
                "docker", "inspect", "--format",
                '{{.State.Status}}|{{index .Config.Labels "com.docker.compose.project"}}|{{index .Config.Labels "com.docker.compose.service"}}|{{range .Mounts}}{{if eq .Destination "' + mount_path + '"}}{{.Name}}{{end}}{{end}}',
                name,
            ])
            state, project, actual_service, actual_volume = metadata.split("|", 3)
            if (state, project, actual_service, actual_volume) != (
                "running", EXPECTED_PROJECT, service, volume
            ):
                failures.append(f"{name} state/project/service/volume does not match expected configuration")
            else:
                print(f"PASS: {name} is running with the expected named volume")
        except (RuntimeError, ValueError) as exc:
            failures.append(f"Cannot verify {name}: {exc}")

    # PostgreSQL is intentionally not queried or changed by this preflight.
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        return 1
    print("STAGE 22 ORCHESTRATION PREFLIGHT: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
