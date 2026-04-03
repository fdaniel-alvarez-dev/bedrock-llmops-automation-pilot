from __future__ import annotations

from ..text import Chunk, chunk_text_words


def chunk_text(*, doc_id: str, text: str, chunk_size_words: int, chunk_overlap_words: int) -> list[Chunk]:
    return chunk_text_words(
        text,
        doc_id=doc_id,
        size=chunk_size_words,
        overlap=chunk_overlap_words,
    )

