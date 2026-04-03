from __future__ import annotations

from dataclasses import dataclass
import time
from typing import Any

from ..bedrock_clients import EmbeddingsClient, LLMClient
from ..errors import BadRequest
from ..text import Chunk
from ..vector_store import VectorStore
from .prompt_builder import RetrievedSource, build_grounded_prompt


@dataclass(frozen=True)
class RetrievalTimings:
    embedding_ms: int
    search_ms: int
    generation_ms: int
    total_ms: int


@dataclass(frozen=True)
class UsageEstimate:
    question_chars: int
    prompt_chars: int
    context_chars: int
    sources_count: int


@dataclass(frozen=True)
class RetrievalResult:
    answer: str
    sources: list[RetrievedSource]
    timings: RetrievalTimings
    usage: UsageEstimate


def _now() -> float:
    return time.perf_counter()


def _ms(start: float, end: float) -> int:
    return int(round((end - start) * 1000))


@dataclass(frozen=True)
class RetrievalService:
    embedder: EmbeddingsClient
    llm: LLMClient
    vector_store: VectorStore
    default_top_k: int = 5
    max_question_chars: int = 2000

    def retrieve_and_generate(
        self,
        *,
        question: str,
        namespace: str | None = None,
        top_k: int | None = None,
        filters: dict[str, Any] | None = None,
    ) -> RetrievalResult:
        _ = namespace, filters
        if not question or not question.strip():
            raise BadRequest("question is required")
        if len(question) > self.max_question_chars:
            raise BadRequest(f"question exceeds MAX_QUESTION_CHARS={self.max_question_chars}")

        t0 = _now()
        t_emb0 = _now()
        q_emb = self.embedder.embed(question)
        t_emb1 = _now()

        t_search0 = _now()
        chunks_scored = self._query_scored(embedding=q_emb, top_k=top_k or self.default_top_k)
        t_search1 = _now()

        if not chunks_scored:
            t1 = _now()
            return RetrievalResult(
                answer="Insufficient context to answer. Please provide the relevant document.",
                sources=[],
                timings=RetrievalTimings(
                    embedding_ms=_ms(t_emb0, t_emb1),
                    search_ms=_ms(t_search0, t_search1),
                    generation_ms=0,
                    total_ms=_ms(t0, t1),
                ),
                usage=UsageEstimate(
                    question_chars=len(question),
                    prompt_chars=len(question),
                    context_chars=0,
                    sources_count=0,
                ),
            )

        sources = [
            RetrievedSource(
                document_key=chunk.doc_id,
                chunk_id=chunk.chunk_id,
                score=float(score),
                text=chunk.text,
            )
            for chunk, score in chunks_scored
        ]
        prompt = build_grounded_prompt(question=question, sources=sources)
        context_chars = sum(len(s.text) for s in sources)

        t_gen0 = _now()
        out = self.llm.generate(prompt)
        t_gen1 = _now()
        t1 = _now()

        return RetrievalResult(
            answer=out,
            sources=sources,
            timings=RetrievalTimings(
                embedding_ms=_ms(t_emb0, t_emb1),
                search_ms=_ms(t_search0, t_search1),
                generation_ms=_ms(t_gen0, t_gen1),
                total_ms=_ms(t0, t1),
            ),
            usage=UsageEstimate(
                question_chars=len(question),
                prompt_chars=len(prompt),
                context_chars=context_chars,
                sources_count=len(sources),
            ),
        )

    def _query_scored(self, *, embedding: list[float], top_k: int) -> list[tuple[Chunk, float]]:
        query_scored = getattr(self.vector_store, "query_scored", None)
        if callable(query_scored):
            return list(query_scored(embedding=embedding, top_k=top_k))
        chunks = self.vector_store.query(embedding=embedding, top_k=top_k)
        return [(c, 0.0) for c in chunks]
