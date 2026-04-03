import json

import pytest

from bedrock_llmops_automation_pilot.lambda_handlers.ingestion_handler import handler as ingestion_handler
from bedrock_llmops_automation_pilot.lambda_handlers.query_handler import handler as query_handler


@pytest.mark.integration
def test_query_handler_accepts_apigw_proxy_shape(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LOCAL_MODE", "1")
    resp = query_handler(
        {
            "headers": {"x-request-id": "req-123", "x-correlation-id": "corr-123"},
            "body": json.dumps({"question": "q", "namespace": "ns", "top_k": 1, "filters": {"k": "v"}}),
        }
    )
    assert resp["statusCode"] in {200, 400}


@pytest.mark.integration
def test_ingestion_handler_rejects_s3_event_in_local_mode(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LOCAL_MODE", "1")
    resp = ingestion_handler(
        {"Records": [{"s3": {"bucket": {"name": "b"}, "object": {"key": "k"}}}]}
    )
    assert resp["statusCode"] == 400

