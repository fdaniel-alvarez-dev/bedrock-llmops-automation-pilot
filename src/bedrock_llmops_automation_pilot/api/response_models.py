from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ErrorResponse:
    error: str
    message: str


@dataclass(frozen=True)
class IngestResponse:
    doc_id: str
    chunks_written: int


@dataclass(frozen=True)
class AskResponse:
    answer: str
    sources: list[dict[str, str]]

