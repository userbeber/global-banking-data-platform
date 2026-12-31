#!/usr/bin/env python3
"""Read-only Stage 20 release checks. This utility never publishes or deploys."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from global_banking_release.manager import (  # noqa: E402
    is_semver,
    load_manifest,
    plan_release,
    validate_manifest,
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Global Banking Data Platform release-management checks (read-only).")
    subparsers = parser.add_subparsers(dest="command", required=True)

    version_parser = subparsers.add_parser("check-version", help="Validate a SemVer 2.0.0 version string.")
    version_parser.add_argument("version")

    manifest_parser = subparsers.add_parser("validate-manifest", help="Validate a fully populated release manifest and readiness gates.")
    manifest_parser.add_argument("manifest", type=Path)

    plan_parser = subparsers.add_parser("plan", help="Run a read-only release preflight; never creates a tag.")
    plan_parser.add_argument("--version", required=True)

    args = parser.parse_args()
    try:
        if args.command == "check-version":
            if not is_semver(args.version):
                print(f"FAIL: {args.version!r} is not valid SemVer 2.0.0.", file=sys.stderr)
                return 2
            print(f"PASS: {args.version} is valid SemVer 2.0.0. No tag was created.")
            return 0

        if args.command == "validate-manifest":
            manifest = load_manifest(args.manifest)
            errors = validate_manifest(manifest, require_ready=True)
            if errors:
                print("RELEASE READINESS: BLOCKED")
                for error in errors:
                    print(f"- {error}")
                return 2
            print("RELEASE READINESS: PASS")
            print("Manifest is complete. This command does not publish or deploy.")
            return 0

        result = plan_release(args.version, ROOT)
        print("RELEASE PLAN: PASS")
        for key, value in result.items():
            print(f"{key}: {value}")
        return 0
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"RELEASE CHECK: BLOCKED — {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
