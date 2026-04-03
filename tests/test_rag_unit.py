import pytest

from bedrock_llmops_automation_pilot.bedrock_clients import (
    FakeBedrockEmbeddingsClient,
    FakeBedrockLLMClient,
)
from bedrock_llmops_automation_pilot.ingestion import ingest_text
from bedrock_llmops_automation_pilot.rag import answer_question
from bedrock_llmops_automation_pilot.vector_store import InMemoryVectorStore


@pytest.mark.unit
def test_rag_returns_sources() -> None:
    store = InMemoryVectorStore()
    embedder = FakeBedrockEmbeddingsClient()
    llm = FakeBedrockLLMClient()

    ingest_text(
        doc_id="doc1",
        text="runbook reiniciar servicio x paso1 paso2 paso3",
        embedder=embedder,
        vector_store=store,
        chunk_size_words=10,
        chunk_overlap_words=0,
    )

    out = answer_question(
        question="como reinicio servicio x?",
        embedder=embedder,
        llm=llm,
        vector_store=store,
        top_k=3,
    )
    assert out.sources
    assert "ANSWER:" in out.answer

