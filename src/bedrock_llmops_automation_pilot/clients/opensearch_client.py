from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..errors import DependencyError
from ..text import Chunk
from ..vector_store import VectorStore


@dataclass(frozen=True)
class OpenSearchServerlessConfig:
    endpoint: str
    index_name: str


class OpenSearchVectorStore(VectorStore):
    def __init__(self, cfg: OpenSearchServerlessConfig) -> None:
        self._cfg = cfg
        self._client = self._build_client()

    def _build_client(self) -> Any:
        try:
            import opensearchpy  # type: ignore
        except Exception as exc:  # pragma: no cover
            raise DependencyError("opensearch-py is required for OpenSearch usage") from exc
        return opensearchpy.OpenSearch(hosts=[self._cfg.endpoint])

    def ensure_index(self) -> None:
        raise NotImplementedError("TODO: add index existence checks and creation")

    def upsert(self, *, chunk: Chunk, embedding: list[float]) -> None:
        _ = chunk, embedding
        raise NotImplementedError("TODO: add vector upsert implementation")

    def query(self, *, embedding: list[float], top_k: int) -> list[Chunk]:
        _ = embedding, top_k
        raise NotImplementedError("TODO: add semantic search implementation")

