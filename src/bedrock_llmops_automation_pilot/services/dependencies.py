from __future__ import annotations

from dataclasses import dataclass

from ..bedrock_clients import EmbeddingsClient, LLMClient
from ..bedrock_clients import (
    BedrockRuntimeEmbeddingsClient,
    BedrockRuntimeLLMClient,
    FakeBedrockEmbeddingsClient,
    FakeBedrockLLMClient,
)
from ..config import Settings
from ..errors import BadRequest
from ..vector_store import InMemoryVectorStore
from ..vector_store import VectorStore
from ..local_persistence import load_vector_store, save_vector_store


@dataclass(frozen=True)
class Dependencies:
    settings: Settings
    vector_store: VectorStore
    store_path: str | None

    embedder: EmbeddingsClient
    llm: LLMClient


def build_dependencies(settings: Settings) -> Dependencies:
    if settings.local_mode:
        store, path = _load_local_store()
        return Dependencies(
            settings=settings,
            vector_store=store,
            store_path=path,
            embedder=FakeBedrockEmbeddingsClient(),
            llm=FakeBedrockLLMClient(),
        )

    if not settings.aws_region:
        raise BadRequest("AWS_REGION is required in non-local mode")

    return Dependencies(
        settings=settings,
        vector_store=InMemoryVectorStore(),
        store_path=None,
        embedder=BedrockRuntimeEmbeddingsClient(region=settings.aws_region, model_id=settings.embed_model_id),
        llm=BedrockRuntimeLLMClient(region=settings.aws_region, model_id=settings.generation_model_id),
    )


def persist_dependencies(deps: Dependencies) -> None:
    if deps.settings.local_mode and deps.store_path and isinstance(deps.vector_store, InMemoryVectorStore):
        save_vector_store(deps.vector_store, deps.store_path)


def _load_local_store() -> tuple[InMemoryVectorStore, str | None]:
    import os

    path = os.getenv("LOCAL_VECTOR_STORE_PATH")
    if path:
        return load_vector_store(path), path
    return InMemoryVectorStore(), None
