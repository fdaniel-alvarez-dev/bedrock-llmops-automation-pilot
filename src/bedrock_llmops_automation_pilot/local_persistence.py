from __future__ import annotations

import json
import os
from pathlib import Path

from .vector_store import InMemoryVectorStore


def load_vector_store(path: str) -> InMemoryVectorStore:
    p = Path(path)
    if not p.exists():
        return InMemoryVectorStore()
    data = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("vector store file must be a JSON list")
    return InMemoryVectorStore.from_jsonable(data)


def save_vector_store(store: InMemoryVectorStore, path: str) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(store.to_jsonable()), encoding="utf-8")
    os.replace(tmp, p)

