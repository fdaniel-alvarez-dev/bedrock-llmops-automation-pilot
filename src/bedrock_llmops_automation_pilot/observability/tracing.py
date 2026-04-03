from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class TraceContext:
    request_id: str | None = None
    correlation_id: str | None = None
    xray_trace_header: str | None = None


def extract_trace_context(event: dict[str, Any]) -> TraceContext:
    headers = event.get("headers") or {}
    if not isinstance(headers, dict):
        headers = {}
    request_id = headers.get("x-request-id") or headers.get("X-Request-Id")
    correlation_id = (
        headers.get("x-correlation-id")
        or headers.get("X-Correlation-Id")
        or headers.get("correlation-id")
        or headers.get("Correlation-Id")
    )
    xray_trace_header = headers.get("x-amzn-trace-id") or headers.get("X-Amzn-Trace-Id")
    return TraceContext(
        request_id=str(request_id) if request_id else None,
        correlation_id=str(correlation_id) if correlation_id else None,
        xray_trace_header=str(xray_trace_header) if xray_trace_header else None,
    )
