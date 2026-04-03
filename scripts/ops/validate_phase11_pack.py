from __future__ import annotations

from pathlib import Path
import sys


REQUIRED = [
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


def main() -> int:
    missing: list[str] = []
    for p in REQUIRED:
        if not Path(p).exists():
            missing.append(p)
    if missing:
        print("Missing phase11 docs:", file=sys.stderr)
        for m in missing:
            print(f"- {m}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

