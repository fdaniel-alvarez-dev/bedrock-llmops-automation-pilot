import json
from pathlib import Path

import pytest

from bedrock_llmops_automation_pilot.local_persistence import load_vector_store, save_vector_store
from bedrock_llmops_automation_pilot.text import Chunk
from bedrock_llmops_automation_pilot.vector_store import InMemoryVectorStore


@pytest.mark.unit
def test_load_vector_store_missing_file_returns_empty(tmp_path: Path) -> None:
    store = load_vector_store(str(tmp_path / "missing.json"))
    assert store.query(embedding=[1.0], top_k=10) == []


@pytest.mark.unit
def test_save_then_load_roundtrip(tmp_path: Path) -> None:
    p = tmp_path / "store.json"
    store = InMemoryVectorStore()
    store.upsert(chunk=Chunk(doc_id="d1", chunk_id="d1:0", text="hello"), embedding=[1.0, 0.0])
    save_vector_store(store, str(p))

    loaded = load_vector_store(str(p))
    out = loaded.query(embedding=[1.0, 0.0], top_k=1)
    assert len(out) == 1
    assert out[0].doc_id == "d1"


@pytest.mark.unit
def test_load_vector_store_requires_json_list(tmp_path: Path) -> None:
    p = tmp_path / "store.json"
    p.write_text(json.dumps({"not": "a list"}), encoding="utf-8")
    with pytest.raises(ValueError):
        _ = load_vector_store(str(p))

