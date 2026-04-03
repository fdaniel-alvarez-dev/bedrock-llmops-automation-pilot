from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from bedrock_llmops_automation_pilot.lambda_handlers.query_handler import handler


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--request", default="fixtures/query_request.sample.json")
    args = p.parse_args(argv)

    os.environ.setdefault("LOCAL_MODE", "1")
    os.environ.setdefault("LOCAL_VECTOR_STORE_PATH", ".local/vectorstore.json")

    body = json.loads(Path(args.request).read_text(encoding="utf-8"))
    resp = handler({"headers": {"x-request-id": "req-local", "x-correlation-id": "corr-local"}, "body": json.dumps(body)})
    print(resp["body"])
    return 0 if int(resp.get("statusCode", 500)) < 300 else 1


if __name__ == "__main__":
    raise SystemExit(main())

