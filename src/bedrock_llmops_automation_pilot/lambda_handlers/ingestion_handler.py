from __future__ import annotations

import json
import time
from typing import Any

from ..config import Settings
from ..errors import AppError, BadRequest
from ..api.request_models import IngestRequest
from ..observability.logging import get_logger, log_error, log_info
from ..observability.tracing import extract_trace_context
from ..services.dependencies import build_dependencies, persist_dependencies
from ..services.ingestion_service import IngestionService


def _parse_s3_event(event: dict[str, Any]) -> tuple[str, str] | None:
    records = event.get("Records")
    if not isinstance(records, list) or not records:
        return None
    rec0 = records[0]
    if not isinstance(rec0, dict):
        return None
    s3 = rec0.get("s3")
    if not isinstance(s3, dict):
        return None
    bucket = (s3.get("bucket") or {}).get("name")
    key = (s3.get("object") or {}).get("key")
    if not bucket or not key:
        return None
    return str(bucket), str(key)


def handler(event: dict[str, Any], context: Any | None = None) -> dict[str, Any]:
    _ = context
    settings = Settings.from_env()
    logger = get_logger(__name__)
    trace = extract_trace_context(event)
    try:
        if not settings.local_mode:
            raise BadRequest("Non-local mode not wired yet (use LOCAL_MODE=1).")

        # For local tests we support:
        # 1) simplified event: {"doc_id": "...", "text": "..."}
        # 2) S3 event shape: {"Records":[{"s3":{"bucket":{"name":...},"object":{"key":...}}}]}
        s3_ref = _parse_s3_event(event)
        if s3_ref is not None:
            bucket, key = s3_ref
            raise BadRequest(f"S3 ingestion not supported in local mode (bucket={bucket}, key={key})")

        req = IngestRequest.from_dict(event)

        deps = build_dependencies(settings)
        svc = IngestionService(
            embedder=deps.embedder,
            vector_store=deps.vector_store,
            chunk_size_words=settings.chunk_size_words,
            chunk_overlap_words=settings.chunk_overlap_words,
            max_doc_chars=settings.max_doc_chars,
        )
        result = svc.ingest(req)
        persist_dependencies(deps)
        log_info(
            logger,
            "ingestion_ok",
            extra={
                "request_id": trace.request_id,
                "correlation_id": trace.correlation_id,
                "doc_id": result.doc_id,
                "chunks_written": result.chunks_written,
                "ingested_at": int(time.time()),
            },
        )
        return {
            "statusCode": 200,
            "headers": {"content-type": "application/json"},
            "body": json.dumps({"doc_id": result.doc_id, "chunks_written": result.chunks_written}),
        }
    except AppError as exc:
        log_error(logger, "ingestion_error", extra={"request_id": trace.request_id, "error": type(exc).__name__})
        return {
            "statusCode": 400,
            "headers": {"content-type": "application/json"},
            "body": json.dumps({"error": type(exc).__name__, "message": str(exc)}),
        }
    except Exception as exc:  # pragma: no cover
        log_error(logger, "ingestion_internal_error", extra={"request_id": trace.request_id, "error": str(exc)})
        return {
            "statusCode": 500,
            "headers": {"content-type": "application/json"},
            "body": json.dumps({"error": "InternalError", "message": "internal error"}),
        }
