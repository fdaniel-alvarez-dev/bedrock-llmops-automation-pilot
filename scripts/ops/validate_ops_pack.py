from __future__ import annotations

from pathlib import Path
import sys


REQUIRED = [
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


def main() -> int:
    missing: list[str] = []
    for p in REQUIRED:
        if not Path(p).exists():
            missing.append(p)
    if missing:
        print("Missing operational docs:", file=sys.stderr)
        for m in missing:
            print(f"- {m}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

