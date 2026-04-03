import json

import pytest

from bedrock_llmops_automation_pilot.lambda_handlers.query_handler import handler


@pytest.mark.unit
def test_query_handler_rejects_invalid_json(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LOCAL_MODE", "1")
    resp = handler({"body": "{not-json}"})
    assert resp["statusCode"] == 400
    body = json.loads(resp["body"])
    assert body["error"] == "BadRequest"


@pytest.mark.unit
def test_query_handler_enforces_max_top_k(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LOCAL_MODE", "1")
    monkeypatch.setenv("MAX_TOP_K", "2")
    resp = handler({"body": json.dumps({"question": "q", "top_k": 3})})
    assert resp["statusCode"] == 400

