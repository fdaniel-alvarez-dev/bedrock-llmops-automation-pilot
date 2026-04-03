from __future__ import annotations

from dataclasses import dataclass

from ..api.request_models import AskRequest
from ..api.response_models import AskResponse
from ..bedrock_clients import EmbeddingsClient, LLMClient
from ..errors import BadRequest
from ..rag import answer_question
from ..vector_store import VectorStore


@dataclass(frozen=True)
class RagService:
    embedder: EmbeddingsClient
    llm: LLMClient
    vector_store: VectorStore
    top_k: int
    max_question_chars: int = 2000

    def ask(self, req: AskRequest) -> AskResponse:
        if len(req.question) > self.max_question_chars:
            raise BadRequest(f"question exceeds MAX_QUESTION_CHARS={self.max_question_chars}")
        ans = answer_question(
            question=req.question,
            embedder=self.embedder,
            llm=self.llm,
            vector_store=self.vector_store,
            top_k=self.top_k,
        )
        return AskResponse(answer=ans.answer, sources=ans.sources)
