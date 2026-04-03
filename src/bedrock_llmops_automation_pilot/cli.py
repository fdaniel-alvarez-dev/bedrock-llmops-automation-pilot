from __future__ import annotations

import argparse
import json

from .api.request_models import AskRequest, IngestRequest
from .config import Settings
from .services.dependencies import build_dependencies, persist_dependencies
from .services.ingestion_service import IngestionService
from .services.rag_service import RagService


def _cmd_ingest(args: argparse.Namespace) -> int:
    settings = Settings.from_env()
    if not settings.local_mode:
        raise SystemExit("Non-local mode not wired yet (use LOCAL_MODE=1).")

    deps = build_dependencies(settings)
    svc = IngestionService(
        embedder=deps.embedder,
        vector_store=deps.vector_store,
        chunk_size_words=settings.chunk_size_words,
        chunk_overlap_words=settings.chunk_overlap_words,
        max_doc_chars=settings.max_doc_chars,
    )
    res = svc.ingest(IngestRequest(doc_id=args.doc_id, text=args.text))
    persist_dependencies(deps)
    print(json.dumps({"doc_id": res.doc_id, "chunks_written": res.chunks_written}))
    return 0


def _cmd_ask(args: argparse.Namespace) -> int:
    settings = Settings.from_env()
    if not settings.local_mode:
        raise SystemExit("Non-local mode not wired yet (use LOCAL_MODE=1).")

    deps = build_dependencies(settings)
    svc = RagService(
        embedder=deps.embedder,
        llm=deps.llm,
        vector_store=deps.vector_store,
        top_k=settings.top_k,
        max_question_chars=settings.max_question_chars,
    )
    ans = svc.ask(AskRequest(question=args.question))
    print(json.dumps({"answer": ans.answer, "sources": ans.sources}))
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="bedrock-llmops-automation-pilot")
    sub = p.add_subparsers(dest="cmd", required=True)

    ingest = sub.add_parser("ingest", help="Ingest a local text document into the vector store")
    ingest.add_argument("--doc-id", required=True)
    ingest.add_argument("--text", required=True)
    ingest.set_defaults(fn=_cmd_ingest)

    ask = sub.add_parser("ask", help="Ask a question using RAG over the ingested documents")
    ask.add_argument("--question", required=True)
    ask.set_defaults(fn=_cmd_ask)

    args = p.parse_args(argv)
    return int(args.fn(args))


if __name__ == "__main__":
    raise SystemExit(main())
