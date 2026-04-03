from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class Metrics:
    counters: dict[str, int]

    def __init__(self) -> None:
        self.counters = {}

    def incr(self, name: str, value: int = 1, **_dims: Any) -> None:
        self.counters[name] = int(self.counters.get(name, 0)) + int(value)

