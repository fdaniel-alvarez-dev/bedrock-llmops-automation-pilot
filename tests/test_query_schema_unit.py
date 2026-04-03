import pytest

from bedrock_llmops_automation_pilot.api.request_models import AskRequest
from bedrock_llmops_automation_pilot.errors import BadRequest


@pytest.mark.unit
def test_query_schema_parses_optional_fields() -> None:
    req = AskRequest.from_dict({"question": "q", "namespace": "ns", "top_k": 4, "filters": {"k": "v"}})
    assert req.namespace == "ns"
    assert req.top_k == 4
    assert req.filters == {"k": "v"}


@pytest.mark.unit
def test_query_schema_rejects_invalid_top_k() -> None:
    with pytest.raises(BadRequest):
        _ = AskRequest.from_dict({"question": "q", "top_k": 0})

