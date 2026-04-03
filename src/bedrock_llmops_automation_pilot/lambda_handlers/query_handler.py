from __future__ import annotations

import json
import uuid
from typing import Any

from ..config import Settings
from ..errors import AppError, BadRequest
from ..api.request_models import AskRequest
from ..observability.logging import get_logger, log_error, log_info
from ..observability.logging import duration_ms, start_timer
from ..observability.tracing import extract_trace_context
from ..services.dependencies import build_dependencies
from ..services.retrieval_service import RetrievalService


def handler(event: dict[str, Any], context: Any | None = None) -> dict[str, Any]:
    _ = context
    settings = Settings.from_env()
    logger = get_logger(__name__)
    trace = extract_trace_context(event)
    try:
        t0 = start_timer()
        body_raw = event.get("body") or "{}"
        if isinstance(body_raw, str):
            try:
                body = json.loads(body_raw)
            except Exception as exc:
                raise BadRequest("invalid json body") from exc
        else:
            body = body_raw
        if not isinstance(body, dict):
            raise BadRequest("body must be an object")
        req = AskRequest.from_dict(body)

        if not settings.local_mode:
            raise BadRequest("Non-local mode not wired yet (use LOCAL_MODE=1).")

        deps = build_dependencies(settings)
        if req.top_k is not None and req.top_k > settings.max_top_k:
            raise BadRequest(f"top_k must be <= MAX_TOP_K={settings.max_top_k}")
        svc = RetrievalService(
            embedder=deps.embedder,
            llm=deps.llm,
            vector_store=deps.vector_store,
            default_top_k=settings.top_k,
            max_question_chars=settings.max_question_chars,
        )
        result = svc.retrieve_and_generate(
            question=req.question,
            namespace=req.namespace,
            top_k=req.top_k,
            filters=req.filters,
        )
        request_id = trace.request_id or str(uuid.uuid4())
        correlation_id = trace.correlation_id or request_id
        log_info(
            logger,
            "query_ok",
            extra={
                "request_id": request_id,
                "correlation_id": correlation_id,
                "sources": len(result.sources),
                "top_k": req.top_k or settings.top_k,
                "duration_ms": duration_ms(t0),
                "question_chars": result.usage.question_chars,
                "prompt_chars": result.usage.prompt_chars,
            },
        )
        return {
            "statusCode": 200,
            "headers": {"content-type": "application/json"},
            "body": json.dumps(
                {
                    "answer": result.answer,
                    "sources": [
                        {
                            "document_key": s.document_key,
                            "chunk_id": s.chunk_id,
                            "score": s.score,
                        }
                        for s in result.sources
                    ],
                    "request_id": request_id,
                    "correlation_id": correlation_id,
                    "timings": {
                        "embedding_ms": result.timings.embedding_ms,
                        "search_ms": result.timings.search_ms,
                        "generation_ms": result.timings.generation_ms,
                        "total_ms": result.timings.total_ms,
                    },
                    "usage": {
                        "question_chars": result.usage.question_chars,
                        "prompt_chars": result.usage.prompt_chars,
                        "context_chars": result.usage.context_chars,
                        "sources_count": result.usage.sources_count,
                    },
                }
            ),
        }
    except AppError as exc:
        request_id = trace.request_id or str(uuid.uuid4())
        correlation_id = trace.correlation_id or request_id
        log_error(
            logger,
            "query_error",
            extra={"request_id": request_id, "correlation_id": correlation_id, "error": type(exc).__name__},
        )
        return {
            "statusCode": 400,
            "headers": {"content-type": "application/json"},
            "body": json.dumps({"error": type(exc).__name__, "message": str(exc)}),
        }
    except Exception as exc:  # pragma: no cover
        request_id = trace.request_id or str(uuid.uuid4())
        correlation_id = trace.correlation_id or request_id
        log_error(
            logger,
            "query_internal_error",
            extra={"request_id": request_id, "correlation_id": correlation_id, "error": str(exc)},
        )
        return {
            "statusCode": 500,
            "headers": {"content-type": "application/json"},
            "body": json.dumps({"error": "InternalError", "message": "internal error"}),
        }
