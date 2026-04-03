from __future__ import annotations

from dataclasses import dataclass

from ..bedrock_clients import (
    BedrockRuntimeEmbeddingsClient,
    EmbeddingsClient,
    FakeBedrockEmbeddingsClient,
)
from ..config import Settings


@dataclass(frozen=True)
class BedrockEmbeddings:
    client: EmbeddingsClient

    def embed_text(self, text: str) -> list[float]:
        return self.client.embed(text)

    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        return [self.embed_text(t) for t in texts]


def build_embeddings_client(settings: Settings) -> BedrockEmbeddings:
    if settings.local_mode:
        return BedrockEmbeddings(client=FakeBedrockEmbeddingsClient())
    return BedrockEmbeddings(
        client=BedrockRuntimeEmbeddingsClient(region=settings.aws_region, model_id=settings.embed_model_id)
    )

