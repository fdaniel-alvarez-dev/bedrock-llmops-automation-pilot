from __future__ import annotations

from dataclasses import dataclass
import hashlib
from typing import Protocol

from .errors import DependencyError


class EmbeddingsClient(Protocol):
    def embed(self, text: str) -> list[float]: ...


class LLMClient(Protocol):
    def generate(self, prompt: str) -> str: ...


@dataclass(frozen=True)
class FakeBedrockEmbeddingsClient:
    dims: int = 32

    def embed(self, text: str) -> list[float]:
        # Stable pseudo-embedding for tests/local mode.
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        vals = list(digest)
        vec = [(vals[i % len(vals)] / 255.0) for i in range(self.dims)]
        return vec


@dataclass(frozen=True)
class FakeBedrockLLMClient:
    def generate(self, prompt: str) -> str:
        # Simple deterministic "generation" for tests.
        return "ANSWER: " + prompt.splitlines()[-1].strip()[:400]


@dataclass(frozen=True)
class BedrockRuntimeEmbeddingsClient:
    region: str
    model_id: str

    def embed(self, text: str) -> list[float]:
        try:
            import boto3  # type: ignore
        except Exception as exc:  # pragma: no cover
            raise DependencyError("boto3 is required for non-local Bedrock calls") from exc

        client = boto3.client("bedrock-runtime", region_name=self.region)
        # Payload shape varies by model family; keeping this intentionally minimal.
        # In real deployment, pin to a known model and payload schema.
        resp = client.invoke_model(
            modelId=self.model_id,
            accept="application/json",
            contentType="application/json",
            body=(f'{{"inputText": {text!r}}}').encode("utf-8"),
        )
        body = resp["body"].read()
        raise NotImplementedError(f"Parse embedding response for {self.model_id}: {body[:120]!r}")


@dataclass(frozen=True)
class BedrockRuntimeLLMClient:
    region: str
    model_id: str

    def generate(self, prompt: str) -> str:
        try:
            import boto3  # type: ignore
        except Exception as exc:  # pragma: no cover
            raise DependencyError("boto3 is required for non-local Bedrock calls") from exc

        client = boto3.client("bedrock-runtime", region_name=self.region)
        resp = client.invoke_model(
            modelId=self.model_id,
            accept="application/json",
            contentType="application/json",
            body=(f'{{"prompt": {prompt!r}}}').encode("utf-8"),
        )
        body = resp["body"].read()
        raise NotImplementedError(f"Parse generation response for {self.model_id}: {body[:120]!r}")

