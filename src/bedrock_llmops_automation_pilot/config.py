from __future__ import annotations

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    local_mode: bool
    app_env: str
    log_level: str
    xray_enabled: bool
    max_question_chars: int
    max_doc_chars: int
    max_top_k: int

    # Bedrock (runtime) – used only in non-local mode.
    aws_region: str
    embed_model_id: str
    generation_model_id: str
    generation_max_tokens: int
    generation_temperature: float

    # RAG behavior
    chunk_size_words: int
    chunk_overlap_words: int
    top_k: int

    @staticmethod
    def _get_int(name: str, default: int) -> int:
        raw = os.getenv(name)
        if raw is None or raw.strip() == "":
            return default
        return int(raw)

    @staticmethod
    def _get_float(name: str, default: float) -> float:
        raw = os.getenv(name)
        if raw is None or raw.strip() == "":
            return default
        return float(raw)

    @classmethod
    def from_env(cls) -> "Settings":
        local_mode = os.getenv("LOCAL_MODE", "1").lower() in {"1", "true", "yes", "y", "on"}
        app_env = os.getenv("APP_ENV", "dev")
        log_level = os.getenv("LOG_LEVEL", "INFO")
        xray_enabled = os.getenv("XRAY_ENABLED", "true").lower() in {"1", "true", "yes", "y", "on"}
        max_question_chars = cls._get_int("MAX_QUESTION_CHARS", 2000)
        max_doc_chars = cls._get_int("MAX_DOC_CHARS", 200_000)
        max_top_k = cls._get_int("MAX_TOP_K", 10)
        aws_region = os.getenv("AWS_REGION", "us-east-1")
        embed_model_id = os.getenv("BEDROCK_EMBED_MODEL_ID", "amazon.titan-embed-text-v1")
        generation_model_id = os.getenv(
            "BEDROCK_GENERATION_MODEL_ID",
            os.getenv("BEDROCK_LLM_MODEL_ID", "anthropic.claude-3-sonnet-20240229-v1:0"),
        )

        # Prefer prompt03 env var names, fall back to current ones.
        chunk_size_words = cls._get_int("MAX_CHUNK_SIZE", cls._get_int("RAG_CHUNK_SIZE_WORDS", 200))
        chunk_overlap_words = cls._get_int("CHUNK_OVERLAP", cls._get_int("RAG_CHUNK_OVERLAP_WORDS", 40))
        top_k = cls._get_int("TOP_K_RESULTS", cls._get_int("RAG_TOP_K", 5))

        generation_max_tokens = cls._get_int("GENERATION_MAX_TOKENS", 800)
        generation_temperature = cls._get_float("GENERATION_TEMPERATURE", 0.2)

        return cls(
            local_mode=local_mode,
            app_env=app_env,
            log_level=log_level,
            xray_enabled=xray_enabled,
            max_question_chars=max_question_chars,
            max_doc_chars=max_doc_chars,
            max_top_k=max_top_k,
            aws_region=aws_region,
            embed_model_id=embed_model_id,
            generation_model_id=generation_model_id,
            generation_max_tokens=generation_max_tokens,
            generation_temperature=generation_temperature,
            chunk_size_words=chunk_size_words,
            chunk_overlap_words=chunk_overlap_words,
            top_k=top_k,
        )
