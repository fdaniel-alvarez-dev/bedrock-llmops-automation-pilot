from __future__ import annotations

from pathlib import Path

import pytest


@pytest.mark.unit
def test_phase11_pack_files_exist() -> None:
    required = [
        "docs/acceptance/acceptance-criteria-matrix.md",
        "docs/verification/verification-matrix.md",
        "docs/verification/non-functional-requirements.md",
        "docs/verification/rag-quality-validation.md",
        "docs/verification/bedrock-usage-and-safety.md",
        "docs/release/release-gates-dev-staging-prod.md",
        "docs/release/uat-plan.md",
        "docs/release/demo-script.md",
        "docs/release/launch-readiness-checklist.md",
        "docs/architecture/adrs.md",
        "docs/handoff/ownership-model.md",
        "docs/handoff/service-catalog.md",
        "docs/handoff/known-issues-and-risks.md",
        "docs/handoff/operating-model.md",
        "docs/release/final-readiness-summary.md",
        "docs/release/post-launch-roadmap.md",
        "docs/verification/phase11-validation-checklist.md",
    ]
    for p in required:
        assert Path(p).exists(), p

