import pytest

from bedrock_llmops_automation_pilot.bedrock_clients import FakeBedrockEmbeddingsClient, FakeBedrockLLMClient
from bedrock_llmops_automation_pilot.services.retrieval_service import RetrievalService
from bedrock_llmops_automation_pilot.text import Chunk
from bedrock_llmops_automation_pilot.vector_store import InMemoryVectorStore


@pytest.mark.unit
def test_retrieval_service_returns_timings_and_sources() -> None:
    store = InMemoryVectorStore()
    store.upsert(chunk=Chunk(doc_id="doc1", chunk_id="doc1:0", text="restart service x"), embedding=[1.0, 0.0])

    svc = RetrievalService(
        embedder=FakeBedrockEmbeddingsClient(dims=2),
        llm=FakeBedrockLLMClient(),
        vector_store=store,
        default_top_k=1,
    )
    out = svc.retrieve_and_generate(question="how to restart service x?")
    assert out.sources
    assert out.timings.total_ms >= 0


@pytest.mark.unit
def test_retrieval_service_returns_fallback_when_no_sources() -> None:
    svc = RetrievalService(
        embedder=FakeBedrockEmbeddingsClient(),
        llm=FakeBedrockLLMClient(),
        vector_store=InMemoryVectorStore(),
        default_top_k=1,
    )
    out = svc.retrieve_and_generate(question="q")
    assert out.sources == []
    assert "Insufficient context" in out.answer
