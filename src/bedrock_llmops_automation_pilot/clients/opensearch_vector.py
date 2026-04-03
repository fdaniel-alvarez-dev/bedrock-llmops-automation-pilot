from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..errors import DependencyError
from ..text import Chunk


@dataclass(frozen=True)
class VectorHit:
    chunk: Chunk
    score: float


@dataclass(frozen=True)
class OpenSearchVectorConfig:
    endpoint: str
    index_name: str


class OpenSearchVectorClient:
    def __init__(self, cfg: OpenSearchVectorConfig) -> None:
        self._cfg = cfg
        self._client = self._build_client()

    def _build_client(self) -> Any:
        try:
            import opensearchpy  # type: ignore
        except Exception as exc:  # pragma: no cover
            raise DependencyError("opensearch-py is required for OpenSearch usage") from exc
        return opensearchpy.OpenSearch(hosts=[self._cfg.endpoint])

    def search_similar(self, *, embedding: list[float], top_k: int) -> list[VectorHit]:
        _ = embedding, top_k
        raise NotImplementedError("TODO: implement OpenSearch Serverless semantic search")

    def upsert_chunks(self, *, chunks: list[Chunk], embeddings: list[list[float]], metadata: dict[str, Any]) -> None:
        _ = chunks, embeddings, metadata
        raise NotImplementedError("TODO: implement OpenSearch Serverless upsert")

