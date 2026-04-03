from __future__ import annotations

from dataclasses import dataclass

from .bedrock_clients import EmbeddingsClient
from .text import chunk_text_words, Chunk
from .vector_store import VectorStore


@dataclass(frozen=True)
class IngestionResult:
    doc_id: str
    chunks_written: int


def ingest_text(
    *,
    doc_id: str,
    text: str,
    embedder: EmbeddingsClient,
    vector_store: VectorStore,
    chunk_size_words: int,
    chunk_overlap_words: int,
) -> IngestionResult:
    chunks = chunk_text_words(
        text,
        doc_id=doc_id,
        size=chunk_size_words,
        overlap=chunk_overlap_words,
    )
    for chunk in chunks:
        embedding = embedder.embed(chunk.text)
        vector_store.upsert(chunk=chunk, embedding=embedding)
    return IngestionResult(doc_id=doc_id, chunks_written=len(chunks))

