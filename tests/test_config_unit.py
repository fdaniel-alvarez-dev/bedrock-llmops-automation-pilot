import pytest

from bedrock_llmops_automation_pilot.config import Settings


@pytest.mark.unit
def test_settings_from_env_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("LOCAL_MODE", raising=False)
    monkeypatch.delenv("APP_ENV", raising=False)
    monkeypatch.delenv("LOG_LEVEL", raising=False)
    monkeypatch.delenv("XRAY_ENABLED", raising=False)
    monkeypatch.delenv("MAX_QUESTION_CHARS", raising=False)
    monkeypatch.delenv("MAX_DOC_CHARS", raising=False)
    monkeypatch.delenv("MAX_TOP_K", raising=False)
    monkeypatch.delenv("AWS_REGION", raising=False)
    monkeypatch.delenv("BEDROCK_EMBED_MODEL_ID", raising=False)
    monkeypatch.delenv("BEDROCK_GENERATION_MODEL_ID", raising=False)
    monkeypatch.delenv("BEDROCK_LLM_MODEL_ID", raising=False)
    monkeypatch.delenv("MAX_CHUNK_SIZE", raising=False)
    monkeypatch.delenv("CHUNK_OVERLAP", raising=False)
    monkeypatch.delenv("TOP_K_RESULTS", raising=False)
    monkeypatch.delenv("RAG_CHUNK_SIZE_WORDS", raising=False)
    monkeypatch.delenv("RAG_CHUNK_OVERLAP_WORDS", raising=False)
    monkeypatch.delenv("RAG_TOP_K", raising=False)
    monkeypatch.delenv("GENERATION_MAX_TOKENS", raising=False)
    monkeypatch.delenv("GENERATION_TEMPERATURE", raising=False)

    s = Settings.from_env()
    assert s.local_mode is True
    assert s.aws_region == "us-east-1"
    assert s.chunk_size_words == 200
    assert s.chunk_overlap_words == 40
    assert s.top_k == 5
    assert s.max_question_chars == 2000
    assert s.max_doc_chars == 200_000
    assert s.max_top_k == 10


@pytest.mark.unit
@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("1", True),
        ("true", True),
        ("YES", True),
        ("on", True),
        ("0", False),
        ("false", False),
        ("no", False),
        ("off", False),
    ],
)
def test_settings_local_mode_parsing(
    monkeypatch: pytest.MonkeyPatch, raw: str, expected: bool
) -> None:
    monkeypatch.setenv("LOCAL_MODE", raw)
    assert Settings.from_env().local_mode is expected


@pytest.mark.unit
def test_settings_int_parsing_invalid_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("RAG_TOP_K", "not-an-int")
    with pytest.raises(ValueError):
        _ = Settings.from_env()
