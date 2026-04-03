from __future__ import annotations

from pathlib import Path

import pytest


@pytest.mark.unit
def test_ops_pack_files_exist() -> None:
    required = [
        "docs/operations/README.md",
        "docs/operations/service_catalog.md",
        "docs/operations/sli_slo_error_budget.md",
        "docs/operations/alert_matrix.md",
        "docs/operations/incidents/incident_severity_matrix.md",
        "docs/operations/incidents/incident_response_playbook.md",
        "docs/operations/incidents/customer_communication_templates.md",
        "docs/operations/deployments/canary_and_rollback_playbook.md",
        "docs/operations/game_days/game_day_plan.md",
        "docs/operations/oncall/oncall_handover_checklist.md",
        "docs/operations/postmortems/postmortem_template.md",
        "docs/operations/postmortems/learning_review_checklist.md",
    ]
    for p in required:
        assert Path(p).exists(), p

