import pytest

from bedrock_llmops_automation_pilot.text import chunk_text_words


@pytest.mark.unit
def test_chunking_basic() -> None:
    chunks = chunk_text_words("a b c d e f g", doc_id="d1", size=3, overlap=1)
    assert [c.text for c in chunks] == ["a b c", "c d e", "e f g"]


@pytest.mark.unit
def test_chunking_overlap_validation() -> None:
    with pytest.raises(ValueError):
        chunk_text_words("a b", doc_id="d1", size=2, overlap=2)

