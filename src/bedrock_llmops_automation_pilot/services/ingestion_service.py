from __future__ import annotations

from dataclasses import dataclass

from ..api.request_models import IngestRequest
from ..api.response_models import IngestResponse
from ..bedrock_clients import EmbeddingsClient
from ..errors import BadRequest
from ..ingestion import ingest_text
from ..vector_store import VectorStore


@dataclass(frozen=True)
class IngestionService:
    embedder: EmbeddingsClient
    vector_store: VectorStore
    chunk_size_words: int
    chunk_overlap_words: int
    max_doc_chars: int = 200_000

    def ingest(self, req: IngestRequest) -> IngestResponse:
        if len(req.text) > self.max_doc_chars:
            raise BadRequest(f"document text exceeds MAX_DOC_CHARS={self.max_doc_chars}")
        res = ingest_text(
            doc_id=req.doc_id,
            text=req.text,
            embedder=self.embedder,
            vector_store=self.vector_store,
            chunk_size_words=self.chunk_size_words,
            chunk_overlap_words=self.chunk_overlap_words,
        )
        return IngestResponse(doc_id=res.doc_id, chunks_written=res.chunks_written)
