import os
from pathlib import Path
import subprocess

import pytest


@pytest.mark.e2e
def test_smoke_script_runs(tmp_path: Path) -> None:
    env = dict(**os.environ)
    env["LOCAL_MODE"] = "1"
    env["LOCAL_VECTOR_STORE_PATH"] = str(tmp_path / "store.json")
    src = str(Path(__file__).resolve().parents[1] / "src")
    env["PYTHONPATH"] = src + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")

    subprocess.run(["python3", "scripts/smoke.py"], check=True, capture_output=True, text=True, env=env)

