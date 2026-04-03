import json
from pathlib import Path

import pytest

from bedrock_llmops_automation_pilot.lambda_handlers.ingestion_handler import handler as ingest_handler
from bedrock_llmops_automation_pilot.lambda_handlers.query_handler import handler as query_handler


@pytest.mark.integration
def test_ingestion_then_query_handlers_share_local_store_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("LOCAL_MODE", "1")
    monkeypatch.setenv("LOCAL_VECTOR_STORE_PATH", str(tmp_path / "store.json"))

    ingest_resp = ingest_handler({"doc_id": "doc1", "text": "runbook: reiniciar servicio x comando restart"})
    assert ingest_resp["statusCode"] == 200

    query_resp = query_handler({"headers": {"x-request-id": "req-1"}, "body": json.dumps({"question": "como reiniciar servicio x?"})})
    assert query_resp["statusCode"] == 200
    body = json.loads(query_resp["body"])
    assert body["sources"]


@pytest.mark.integration
def test_query_handler_requires_question(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LOCAL_MODE", "1")
    resp = query_handler({"body": "{}"})
    assert resp["statusCode"] == 400
    body = json.loads(resp["body"])
    assert body["error"] == "BadRequest"


@pytest.mark.integration
def test_ingestion_handler_requires_doc_id_and_text(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LOCAL_MODE", "1")
    resp = ingest_handler({"doc_id": "doc1"})
    assert resp["statusCode"] == 400
