from __future__ import annotations

import json
import logging
import os
import sys
import time
from typing import Any


def _level_from_env() -> int:
    raw = os.getenv("LOG_LEVEL", "INFO").upper().strip()
    return getattr(logging, raw, logging.INFO)


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:  # noqa: A003
        payload: dict[str, Any] = {
            "ts": time.time(),
            "level": record.levelname,
            "logger": record.name,
            "msg": record.getMessage(),
        }
        extra = getattr(record, "extra", None)
        if isinstance(extra, dict):
            payload.update(extra)
        return json.dumps(payload, ensure_ascii=False)


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(_level_from_env())
    handler = logging.StreamHandler(stream=sys.stderr)
    handler.setFormatter(JsonFormatter())
    logger.addHandler(handler)
    logger.propagate = False
    return logger


def log_info(logger: logging.Logger, msg: str, *, extra: dict[str, Any] | None = None) -> None:
    logger.info(msg, extra={"extra": extra or {}})


def log_error(logger: logging.Logger, msg: str, *, extra: dict[str, Any] | None = None) -> None:
    logger.error(msg, extra={"extra": extra or {}})


def start_timer() -> float:
    return time.perf_counter()


def duration_ms(start: float) -> int:
    return int(round((time.perf_counter() - start) * 1000))
