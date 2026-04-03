import pytest

from bedrock_llmops_automation_pilot.errors import BadRequest
from bedrock_llmops_automation_pilot.utils.validators import require_non_empty_str


@pytest.mark.unit
def test_require_non_empty_str_accepts_string() -> None:
    assert require_non_empty_str("x", field="f") == "x"


@pytest.mark.unit
def test_require_non_empty_str_coerces_non_string() -> None:
    assert require_non_empty_str(123, field="f") == "123"


@pytest.mark.unit
def test_require_non_empty_str_rejects_missing() -> None:
    with pytest.raises(BadRequest):
        _ = require_non_empty_str(None, field="f")


@pytest.mark.unit
def test_require_non_empty_str_rejects_blank() -> None:
    with pytest.raises(BadRequest):
        _ = require_non_empty_str("   ", field="f")

