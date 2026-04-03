from __future__ import annotations

from dataclasses import dataclass

from ..errors import BadRequest
from ..utils.validators import require_non_empty_str


@dataclass(frozen=True)
class IngestRequest:
    doc_id: str
    text: str

    @classmethod
    def from_dict(cls, data: dict) -> "IngestRequest":
        doc_id = require_non_empty_str(data.get("doc_id"), field="doc_id")
        text = require_non_empty_str(data.get("text"), field="text")
        return cls(doc_id=doc_id, text=text)


@dataclass(frozen=True)
class AskRequest:
    question: str
    namespace: str | None = None
    top_k: int | None = None
    filters: dict | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "AskRequest":
        question = require_non_empty_str(data.get("question"), field="question")
        namespace_raw = data.get("namespace")
        namespace = str(namespace_raw) if namespace_raw is not None and str(namespace_raw).strip() else None
        top_k_raw = data.get("top_k")
        if top_k_raw is None:
            top_k = None
        else:
            try:
                top_k = int(top_k_raw)
            except Exception as exc:
                raise BadRequest("top_k must be an integer") from exc
            if top_k <= 0:
                raise BadRequest("top_k must be > 0")
        filters = data.get("filters")
        if filters is not None and not isinstance(filters, dict):
            raise BadRequest("filters must be an object")
        return cls(question=question, namespace=namespace, top_k=top_k, filters=filters)
