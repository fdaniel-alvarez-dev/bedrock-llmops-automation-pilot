import pytest

from bedrock_llmops_automation_pilot.api.request_models import IngestRequest
from bedrock_llmops_automation_pilot.bedrock_clients import FakeBedrockEmbeddingsClient, FakeBedrockLLMClient
from bedrock_llmops_automation_pilot.errors import BadRequest
from bedrock_llmops_automation_pilot.services.ingestion_service import IngestionService
from bedrock_llmops_automation_pilot.services.retrieval_service import RetrievalService
from bedrock_llmops_automation_pilot.vector_store import InMemoryVectorStore


@pytest.mark.unit
def test_retrieval_rejects_too_long_question() -> None:
    svc = RetrievalService(
        embedder=FakeBedrockEmbeddingsClient(),
        llm=FakeBedrockLLMClient(),
        vector_store=InMemoryVectorStore(),
        max_question_chars=3,
    )
    with pytest.raises(BadRequest):
        _ = svc.retrieve_and_generate(question="abcd")


@pytest.mark.unit
def test_ingestion_rejects_too_long_document() -> None:
    svc = IngestionService(
        embedder=FakeBedrockEmbeddingsClient(),
        vector_store=InMemoryVectorStore(),
        chunk_size_words=10,
        chunk_overlap_words=0,
        max_doc_chars=3,
    )
    with pytest.raises(BadRequest):
        _ = svc.ingest(IngestRequest(doc_id="d1", text="abcd"))

