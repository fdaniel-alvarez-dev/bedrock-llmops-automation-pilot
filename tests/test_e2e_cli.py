import json
import os
from pathlib import Path
import subprocess

import pytest


@pytest.mark.e2e
def test_cli_ingest_and_ask(tmp_path: Path) -> None:
    env = dict(**os.environ)
    env["LOCAL_MODE"] = "1"
    env["LOCAL_VECTOR_STORE_PATH"] = str(tmp_path / "store.json")
    src = str(Path(__file__).resolve().parents[1] / "src")
    env["PYTHONPATH"] = src + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")

    ingest = subprocess.run(
        [
            "python3",
            "-m",
            "bedrock_llmops_automation_pilot.cli",
            "ingest",
            "--doc-id",
            "doc1",
            "--text",
            "manual tecnico: para reiniciar servicio x, ejecutar comando restart.",
        ],
        check=True,
        capture_output=True,
        text=True,
        env=env,
    )
    ingest_out = json.loads(ingest.stdout)
    assert ingest_out["doc_id"] == "doc1"

    ask = subprocess.run(
        [
            "python3",
            "-m",
            "bedrock_llmops_automation_pilot.cli",
            "ask",
            "--question",
            "como reiniciar servicio x?",
        ],
        check=True,
        capture_output=True,
        text=True,
        env=env,
    )
    ask_out = json.loads(ask.stdout)
    assert "answer" in ask_out
    assert "sources" in ask_out
    assert ask_out["sources"]
