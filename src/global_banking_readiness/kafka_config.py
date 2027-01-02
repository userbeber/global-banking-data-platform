"""Read only the non-secret Kafka bootstrap setting from process or local env."""

from __future__ import annotations

import os
from pathlib import Path


def load_kafka_bootstrap_servers(repo_root: Path) -> str:
    """Return Kafka bootstrap servers without loading or printing S3 secrets."""
    value = os.getenv("KAFKA_BOOTSTRAP_SERVERS")
    if value and value.strip():
        return value.strip()

    env_file = repo_root / "infra" / "local" / ".env"
    if env_file.is_file():
        for raw_line in env_file.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, raw_value = line.split("=", 1)
            if key.strip() == "KAFKA_BOOTSTRAP_SERVERS":
                value = raw_value.strip().strip('"').strip("'")
                if value:
                    return value
    return "localhost:19092"
