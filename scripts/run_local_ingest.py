from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from bedrock_llmops_automation_pilot.api.request_models import IngestRequest
from bedrock_llmops_automation_pilot.config import Settings
from bedrock_llmops_automation_pilot.services.dependencies import build_dependencies, persist_dependencies
from bedrock_llmops_automation_pilot.services.ingestion_service import IngestionService


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--path", default="fixtures/sample_doc_01.md")
    p.add_argument("--doc-id", default="fixtures/sample_doc_01.md")
    args = p.parse_args(argv)

    os.environ.setdefault("LOCAL_MODE", "1")
    os.environ.setdefault("LOCAL_VECTOR_STORE_PATH", ".local/vectorstore.json")

    settings = Settings.from_env()
    if not settings.local_mode:
        raise SystemExit("LOCAL_MODE must be enabled for local ingest.")

    text = Path(args.path).read_text(encoding="utf-8")
    req = IngestRequest(doc_id=args.doc_id, text=text)

    deps = build_dependencies(settings)
    svc = IngestionService(
        embedder=deps.embedder,
        vector_store=deps.vector_store,
        chunk_size_words=settings.chunk_size_words,
        chunk_overlap_words=settings.chunk_overlap_words,
        max_doc_chars=settings.max_doc_chars,
    )
    res = svc.ingest(req)
    persist_dependencies(deps)
    print(json.dumps({"doc_id": res.doc_id, "chunks_written": res.chunks_written}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

