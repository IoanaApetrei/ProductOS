#!/usr/bin/env python3
"""
Score a run using a simple rubric (optional).

Usage:
  python tools/score_decision.py memory/projects/<project>/runs/<run_id>
"""
import json
import sys
from pathlib import Path

DIMENSIONS = [
    "problem_clarity",
    "icp_clarity",
    "evidence_strength",
    "feasibility",
    "roi_plausibility",
    "risk_management",
    "validation_plan_quality",
    "scope_discipline",
]

def main():
    if len(sys.argv) != 2:
        print("Usage: python tools/score_decision.py <run_dir>")
        sys.exit(1)

    run_dir = Path(sys.argv[1])
    synth_path = run_dir / "90-synthesis.json"
    if not synth_path.exists():
        raise FileNotFoundError(f"90-synthesis.json not found at {synth_path}")

    synthesis = json.loads(synth_path.read_text(encoding="utf-8"))

    # Heuristic scoring: you can replace with manual or LLM-based scoring.
    score = {d: 3 for d in DIMENSIONS}
    total = sum(score.values())
    out = {"run_id": synthesis.get("run_id", run_dir.name), "scores": score, "total": total, "max": 5 * len(DIMENSIONS)}

    out_path = run_dir / "score.json"
    out_path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"Wrote {out_path}")

if __name__ == "__main__":
    main()
