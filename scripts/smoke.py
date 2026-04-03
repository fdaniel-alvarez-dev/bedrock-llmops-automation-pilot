from __future__ import annotations

import json
import subprocess
import sys


def _run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, check=True, capture_output=True, text=True)
    return p.stdout.strip()


def main() -> int:
    _run([sys.executable, "scripts/run_local_ingest.py"])
    out = _run([sys.executable, "scripts/run_local_query.py"])
    payload = json.loads(out)
    assert payload["answer"]
    assert payload["sources"]
    assert payload["timings"]["total_ms"] >= 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

