from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Protocol

from .text import Chunk


class VectorStore(Protocol):
    def upsert(self, *, chunk: Chunk, embedding: list[float]) -> None: ...
    def query(self, *, embedding: list[float], top_k: int) -> list[Chunk]: ...


def _cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b, strict=False))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0.0 or nb == 0.0:
        return 0.0
    return dot / (na * nb)


@dataclass
class InMemoryVectorStore:
    _items: list[tuple[list[float], Chunk]]

    def __init__(self) -> None:
        self._items = []

    def upsert(self, *, chunk: Chunk, embedding: list[float]) -> None:
        self._items.append((embedding, chunk))

    def query(self, *, embedding: list[float], top_k: int) -> list[Chunk]:
        return [chunk for chunk, _score in self.query_scored(embedding=embedding, top_k=top_k)]

    def query_scored(self, *, embedding: list[float], top_k: int) -> list[tuple[Chunk, float]]:
        scored = [(chunk, _cosine(embedding, emb)) for emb, chunk in self._items]
        scored.sort(key=lambda t: t[1], reverse=True)
        return scored[: max(0, top_k)]

    def to_jsonable(self) -> list[dict]:
        return [
            {
                "embedding": emb,
                "chunk": {
                    "doc_id": chunk.doc_id,
                    "chunk_id": chunk.chunk_id,
                    "text": chunk.text,
                },
            }
            for emb, chunk in self._items
        ]

    @classmethod
    def from_jsonable(cls, data: list[dict]) -> "InMemoryVectorStore":
        store = cls()
        for item in data:
            chunk_d = item["chunk"]
            store._items.append(
                (
                    list(item["embedding"]),
                    Chunk(
                        doc_id=str(chunk_d["doc_id"]),
                        chunk_id=str(chunk_d["chunk_id"]),
                        text=str(chunk_d["text"]),
                    ),
                )
            )
        return store
