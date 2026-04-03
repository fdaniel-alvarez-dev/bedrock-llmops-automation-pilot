from __future__ import annotations

from typing import Any

from ..errors import BadRequest


def require_non_empty_str(value: Any, *, field: str) -> str:
    if value is None:
        raise BadRequest(f"{field} is required")
    if not isinstance(value, str):
        value = str(value)
    if not value.strip():
        raise BadRequest(f"{field} must be a non-empty string")
    return value


def require_int(value: Any, *, field: str, min_value: int | None = None) -> int:
    if value is None:
        raise BadRequest(f"{field} is required")
    try:
        iv = int(value)
    except Exception as exc:
        raise BadRequest(f"{field} must be an integer") from exc
    if min_value is not None and iv < min_value:
        raise BadRequest(f"{field} must be >= {min_value}")
    return iv
