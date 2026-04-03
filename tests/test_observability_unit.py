import json
import logging

import pytest

from bedrock_llmops_automation_pilot.observability.logging import JsonFormatter
from bedrock_llmops_automation_pilot.observability.tracing import extract_trace_context


@pytest.mark.unit
def test_json_formatter_emits_json() -> None:
    fmt = JsonFormatter()
    record = logging.LogRecord(
        name="t",
        level=logging.INFO,
        pathname=__file__,
        lineno=1,
        msg="hello",
        args=(),
        exc_info=None,
    )
    record.extra = {"request_id": "r1"}  # type: ignore[attr-defined]
    out = fmt.format(record)
    payload = json.loads(out)
    assert payload["msg"] == "hello"
    assert payload["level"] == "INFO"
    assert payload["request_id"] == "r1"


@pytest.mark.unit
def test_extract_trace_context_from_headers() -> None:
    ctx = extract_trace_context(
        {
            "headers": {
                "x-request-id": "req-123",
                "x-correlation-id": "corr-123",
                "x-amzn-trace-id": "Root=1-abc",
            }
        }
    )
    assert ctx.request_id == "req-123"
    assert ctx.correlation_id == "corr-123"
    assert ctx.xray_trace_header == "Root=1-abc"
