"""Resume JSON schema validation."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft7Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "data" / "resume.schema.json"


class ValidationError(Exception):
    """Raised when resume data fails schema validation."""


def _load_schema() -> dict[str, Any]:
    return json.loads(SCHEMA_PATH.read_text())


def validate_resume(data: dict[str, Any]) -> None:
    """Validate resume data against schema. Raises ValidationError on failure."""
    validator = Draft7Validator(_load_schema(), format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(data), key=lambda e: list(e.absolute_path))
    if errors:
        first = errors[0]
        path = ".".join(str(p) for p in first.absolute_path) or "<root>"
        raise ValidationError(f"[{path}] {first.message}")


def main() -> int:
    resume = json.loads((ROOT / "data" / "resume.json").read_text())
    try:
        validate_resume(resume)
    except ValidationError as e:
        print(f"❌ resume.json invalid: {e}")
        return 1
    print("✅ resume.json is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
