import pytest

from bedrock_llmops_automation_pilot.services.chunker import chunk_text


@pytest.mark.unit
def test_chunker_splits_words() -> None:
    chunks = chunk_text(doc_id="d1", text="a b c d e f", chunk_size_words=3, chunk_overlap_words=1)
    assert [c.text for c in chunks] == ["a b c", "c d e", "e f"]

