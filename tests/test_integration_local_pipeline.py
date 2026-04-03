import pytest

from bedrock_llmops_automation_pilot.bedrock_clients import (
    FakeBedrockEmbeddingsClient,
    FakeBedrockLLMClient,
)
from bedrock_llmops_automation_pilot.ingestion import ingest_text
from bedrock_llmops_automation_pilot.rag import answer_question
from bedrock_llmops_automation_pilot.vector_store import InMemoryVectorStore


@pytest.mark.integration
def test_ingestion_then_query_end_to_end_local() -> None:
    store = InMemoryVectorStore()
    embedder = FakeBedrockEmbeddingsClient()
    llm = FakeBedrockLLMClient()

    res = ingest_text(
        doc_id="incident-123",
        text=(
            "postmortem incidente 123: causa raiz timeout. mitigacion: aumentar timeouts.\n"
            "runbook: rollback version, reiniciar servicio, validar healthchecks.\n"
        ),
        embedder=embedder,
        vector_store=store,
        chunk_size_words=20,
        chunk_overlap_words=5,
    )
    assert res.chunks_written >= 1

    ans = answer_question(
        question="que mitigacion se aplico al incidente 123?",
        embedder=embedder,
        llm=llm,
        vector_store=store,
        top_k=5,
    )
    assert ans.sources
    assert ans.answer.startswith("ANSWER:")

