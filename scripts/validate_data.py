#!/usr/bin/env python3
"""Validate the career-facts and website-content JSON files against their schemas.

Requires the ``jsonschema`` package. Run:
    python3 scripts/validate_data.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
PAIRS = (
    (ROOT / "data" / "cv.json", ROOT / "data" / "cv.schema.json"),
    (ROOT / "data" / "site.json", ROOT / "data" / "site.schema.json"),
)


def main() -> int:
    failed = False
    for data_path, schema_path in PAIRS:
        data = json.loads(data_path.read_text(encoding="utf-8"))
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        errors = sorted(
            Draft202012Validator(schema).iter_errors(data),
            key=lambda error: list(error.absolute_path),
        )
        if errors:
            failed = True
            for error in errors:
                location = "/".join(str(part) for part in error.absolute_path) or "<root>"
                print(f"{data_path.name}:{location}: {error.message}", file=sys.stderr)
        else:
            print(f"{data_path.relative_to(ROOT)} is valid against {schema_path.name}.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
