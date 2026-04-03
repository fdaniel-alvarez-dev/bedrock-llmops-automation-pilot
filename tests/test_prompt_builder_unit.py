import pytest

from bedrock_llmops_automation_pilot.services.prompt_builder import RetrievedSource, build_grounded_prompt


@pytest.mark.unit
def test_prompt_builder_includes_sources_and_question() -> None:
    prompt = build_grounded_prompt(
        question="How do we promote changes?",
        sources=[
            RetrievedSource(document_key="runbooks/deploy.md", chunk_id="c1", score=0.9, text="Use CI pipelines."),
            RetrievedSource(document_key="runbooks/deploy.md", chunk_id="c2", score=0.8, text="Review plans."),
        ],
    )
    assert "SOURCES:" in prompt
    assert "QUESTION: How do we promote changes?" in prompt
    assert "document_key=runbooks/deploy.md" in prompt
    assert "cite it as [SRC N]" in prompt

