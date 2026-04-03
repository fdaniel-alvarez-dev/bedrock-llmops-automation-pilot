from __future__ import annotations

from dataclasses import dataclass

from .bedrock_clients import EmbeddingsClient, LLMClient
from .errors import BadRequest
from .vector_store import VectorStore


@dataclass(frozen=True)
class RagAnswer:
    answer: str
    sources: list[dict[str, str]]


def build_prompt(*, question: str, contexts: list[str]) -> str:
    context_block = "\n\n".join(f"[CTX {i+1}]\n{c}" for i, c in enumerate(contexts))
    return (
        "You are an internal technical assistant. Answer using ONLY the provided context.\n"
        "If context is insufficient, say so and ask for the missing document.\n\n"
        f"{context_block}\n\n"
        f"QUESTION: {question}\n"
        "ANSWER:"
    )


def answer_question(
    *,
    question: str,
    embedder: EmbeddingsClient,
    llm: LLMClient,
    vector_store: VectorStore,
    top_k: int,
) -> RagAnswer:
    if not question or not question.strip():
        raise BadRequest("question is required")

    q_emb = embedder.embed(question)
    chunks = vector_store.query(embedding=q_emb, top_k=top_k)
    contexts = [c.text for c in chunks]
    prompt = build_prompt(question=question, contexts=contexts)
    out = llm.generate(prompt)
    sources = [{"doc_id": c.doc_id, "chunk_id": c.chunk_id} for c in chunks]
    return RagAnswer(answer=out, sources=sources)

