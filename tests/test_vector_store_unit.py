import pytest

from bedrock_llmops_automation_pilot.text import Chunk
from bedrock_llmops_automation_pilot.vector_store import InMemoryVectorStore


@pytest.mark.unit
def test_vector_store_top_k_bounds() -> None:
    store = InMemoryVectorStore()
    store.upsert(chunk=Chunk(doc_id="d1", chunk_id="d1:0", text="a"), embedding=[1.0, 0.0])
    assert store.query(embedding=[1.0, 0.0], top_k=0) == []
    assert store.query(embedding=[1.0, 0.0], top_k=-5) == []


@pytest.mark.unit
def test_vector_store_orders_by_similarity() -> None:
    store = InMemoryVectorStore()
    store.upsert(chunk=Chunk(doc_id="d1", chunk_id="d1:0", text="a"), embedding=[1.0, 0.0])
    store.upsert(chunk=Chunk(doc_id="d2", chunk_id="d2:0", text="b"), embedding=[0.0, 1.0])

    out = store.query(embedding=[1.0, 0.0], top_k=2)
    assert [c.doc_id for c in out] == ["d1", "d2"]


@pytest.mark.unit
def test_vector_store_zero_vector_similarity_safe() -> None:
    store = InMemoryVectorStore()
    store.upsert(chunk=Chunk(doc_id="d1", chunk_id="d1:0", text="a"), embedding=[0.0, 0.0])
    out = store.query(embedding=[0.0, 0.0], top_k=1)
    assert len(out) == 1

