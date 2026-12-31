#!/usr/bin/env python3
# Apply the two Stage 19 safety changes only when the expected baseline is present.
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
transform_path = ROOT / "src/global_banking_pipeline/transform.py"
settings_path = ROOT / "src/global_banking_pipeline/settings.py"

transform_original = transform_path.read_text(encoding="utf-8")
settings_original = settings_path.read_text(encoding="utf-8")

# Detect the complete state first, so a partial/unknown patch never causes an overwrite.
transform_done = (
    "OR amount_minor_units_normalized < 0" in transform_original
    and "duplicate event_id group(s)" in transform_original
)
settings_done = (
    "from dataclasses import dataclass, field" in settings_original
    and "s3_access_key: str = field(repr=False)" in settings_original
    and "s3_secret_key: str = field(repr=False)" in settings_original
)

if transform_done and settings_done:
    print("PASS: Stage 19 safety patches were already applied; no files changed.")
    raise SystemExit(0)
if ("OR amount_minor_units_normalized < 0" in transform_original) != ("duplicate event_id group(s)" in transform_original):
    raise SystemExit("ERROR: transform.py contains a partial Stage 19 patch. Inspect manually; no files changed.")
if ("s3_access_key: str = field(repr=False)" in settings_original) != ("s3_secret_key: str = field(repr=False)" in settings_original):
    raise SystemExit("ERROR: settings.py contains a partial secret-redaction patch. Inspect manually; no files changed.")

transform_updated = transform_original
settings_updated = settings_original

if not transform_done:
    invalid_anchor = "                       OR amount_minor_units_normalized IS NULL\n"
    if transform_updated.count(invalid_anchor) != 1:
        raise SystemExit("ERROR: expected amount-validation anchor not found exactly once; no files changed.")
    transform_updated = transform_updated.replace(
        invalid_anchor,
        invalid_anchor + "                       OR amount_minor_units_normalized < 0\n",
        1,
    )
    gold_anchor = "        # Create Gold with one row per currency code and no cross-currency sum.\n"
    if transform_updated.count(gold_anchor) != 1:
        raise SystemExit("ERROR: expected Gold-creation anchor not found exactly once; no files changed.")
    duplicate_block = "\n".join([
        "        # Reject duplicate event identifiers before any monetary aggregation.",
        "        duplicate_event_id_groups = connection.execute(",
        '            ' + chr(34) * 3,
        "            SELECT COUNT(*)",
        "            FROM (",
        "                SELECT event_id",
        "                FROM silver_payment_events",
        "                GROUP BY event_id",
        "                HAVING COUNT(*) > 1",
        "            )",
        '            ' + chr(34) * 3,
        "        ).fetchone()[0]",
        "",
        "        # Stop when the same immutable event was supplied more than once.",
        "        if duplicate_event_id_groups:",
        "            raise ValueError(",
        '                "Silver quality gate failed: "',
        '                f"{duplicate_event_id_groups} duplicate event_id group(s) were found."',
        "            )",
        "",
    ]) + "\n"
    transform_updated = transform_updated.replace(gold_anchor, duplicate_block + gold_anchor, 1)

if not settings_done:
    dataclass_anchor = "from dataclasses import dataclass\n"
    if settings_updated.count(dataclass_anchor) != 1:
        raise SystemExit("ERROR: expected settings dataclass import not found exactly once; no files changed.")
    settings_updated = settings_updated.replace(dataclass_anchor, "from dataclasses import dataclass, field\n", 1)
    access_anchor = "    s3_access_key: str\n"
    secret_anchor = "    s3_secret_key: str\n"
    if settings_updated.count(access_anchor) != 1 or settings_updated.count(secret_anchor) != 1:
        raise SystemExit("ERROR: expected Settings credential fields not found exactly once; no files changed.")
    settings_updated = settings_updated.replace(access_anchor, "    s3_access_key: str = field(repr=False)\n", 1)
    settings_updated = settings_updated.replace(secret_anchor, "    s3_secret_key: str = field(repr=False)\n", 1)

# All validations have passed; now write the two updated files.
if transform_updated != transform_original:
    transform_path.write_text(transform_updated, encoding="utf-8")
if settings_updated != settings_original:
    settings_path.write_text(settings_updated, encoding="utf-8")

print("PASS: negative normalized amounts are rejected before Gold aggregation.")
print("PASS: duplicate event_id groups are rejected before Gold aggregation.")
print("PASS: S3 credentials are excluded from Settings representations.")
print("PASS: Stage 19 safety patches applied; no other source files modified.")
