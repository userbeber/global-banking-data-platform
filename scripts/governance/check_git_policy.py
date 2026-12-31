#!/usr/bin/env python3
"""CLI wrapper for Stage 17 Git policy validation."""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "src"))

from global_banking_governance.policy import (  # noqa: E402
    validate_branch_name,
    validate_commit_subject,
    validate_release_tag,
)


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(
            "Usage: check_git_policy.py branch NAME | commit-message FILE | tag TAG",
            file=sys.stderr,
        )
        return 2

    policy, value = argv[1], argv[2]
    if policy == "branch":
        valid, message = validate_branch_name(value)
    elif policy == "tag":
        valid, message = validate_release_tag(value)
    elif policy == "commit-message":
        try:
            subject = Path(value).read_text(encoding="utf-8").splitlines()[0]
        except (OSError, IndexError) as exc:
            print(f"ERROR: cannot read commit message: {exc}", file=sys.stderr)
            return 2
        valid, message = validate_commit_subject(subject)
    else:
        print(f"Unknown policy: {policy}", file=sys.stderr)
        return 2

    stream = print if valid else lambda text: print(text, file=sys.stderr)
    stream(("PASS: " if valid else "FAIL: ") + message)
    return 0 if valid else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
