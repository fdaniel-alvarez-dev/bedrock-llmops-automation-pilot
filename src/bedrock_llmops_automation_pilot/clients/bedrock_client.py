from __future__ import annotations

from dataclasses import dataclass

from ..bedrock_clients import (
    BedrockRuntimeEmbeddingsClient,
    BedrockRuntimeLLMClient,
    EmbeddingsClient,
    FakeBedrockEmbeddingsClient,
    FakeBedrockLLMClient,
    LLMClient,
)
from ..config import Settings


@dataclass(frozen=True)
class BedrockClients:
    embedder: EmbeddingsClient
    llm: LLMClient


def build_bedrock_clients(settings: Settings) -> BedrockClients:
    if settings.local_mode:
        return BedrockClients(embedder=FakeBedrockEmbeddingsClient(), llm=FakeBedrockLLMClient())
    return BedrockClients(
        embedder=BedrockRuntimeEmbeddingsClient(region=settings.aws_region, model_id=settings.embed_model_id),
        llm=BedrockRuntimeLLMClient(region=settings.aws_region, model_id=settings.generation_model_id),
    )

