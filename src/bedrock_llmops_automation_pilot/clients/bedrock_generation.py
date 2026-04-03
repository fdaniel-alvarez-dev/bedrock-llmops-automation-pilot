from __future__ import annotations

from dataclasses import dataclass

from ..bedrock_clients import BedrockRuntimeLLMClient, FakeBedrockLLMClient, LLMClient
from ..config import Settings


@dataclass(frozen=True)
class BedrockGeneration:
    client: LLMClient

    def generate_answer(self, prompt: str) -> str:
        return self.client.generate(prompt)


def build_generation_client(settings: Settings) -> BedrockGeneration:
    if settings.local_mode:
        return BedrockGeneration(client=FakeBedrockLLMClient())
    return BedrockGeneration(
        client=BedrockRuntimeLLMClient(region=settings.aws_region, model_id=settings.generation_model_id)
    )

