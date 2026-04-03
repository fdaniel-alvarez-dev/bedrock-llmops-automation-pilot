from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    doc_id: str
    chunk_id: str
    text: str


def chunk_text_words(text: str, *, doc_id: str, size: int, overlap: int) -> list[Chunk]:
    words = [w for w in text.split() if w]
    if size <= 0:
        raise ValueError("size must be > 0")
    if overlap < 0:
        raise ValueError("overlap must be >= 0")
    if overlap >= size:
        raise ValueError("overlap must be < size")

    chunks: list[Chunk] = []
    start = 0
    chunk_index = 0
    while start < len(words):
        end = min(start + size, len(words))
        chunk_words = words[start:end]
        chunks.append(
            Chunk(
                doc_id=doc_id,
                chunk_id=f"{doc_id}:{chunk_index}",
                text=" ".join(chunk_words),
            )
        )
        chunk_index += 1
        if end == len(words):
            break
        start = end - overlap
    return chunks

