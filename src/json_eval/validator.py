"""Structured JSON output validator for LLM responses (required keys, types, and enums)."""

from __future__ import annotations

import json


def validate_structured_json(raw_text: str, required_fields: dict[str, type], enums: dict[str, set] | None = None) -> dict:
    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        return {"valid": False, "errors": [f"Invalid JSON: {exc.msg}"]}
    if not isinstance(data, dict):
        return {"valid": False, "errors": ["Root JSON value must be an object"]}

    errors: list[str] = []
    for key, expected_type in required_fields.items():
        if key not in data:
            errors.append(f"Missing key: {key}")
        elif not isinstance(data[key], expected_type):
            errors.append(f"Key {key} expected {expected_type.__name__}")
        elif enums and key in enums and data[key] not in enums[key]:
            errors.append(f"Key {key} value {data[key]!r} not in allowed enum")
    return {"valid": len(errors) == 0, "errors": errors}
