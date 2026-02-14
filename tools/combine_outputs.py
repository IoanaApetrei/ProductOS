#!/usr/bin/env python3
"""
Combine agent outputs + brief into a single JSON bundle for archival or downstream processing.

Usage:
  python tools/combine_outputs.py memory/projects/<project>/runs/<run_id>
"""
import json
import sys
from pathlib import Path

def main():
    if len(sys.argv) != 2:
        print("Usage: python tools/combine_outputs.py <run_dir>")
        sys.exit(1)

    run_dir = Path(sys.argv[1])
    project_dir = run_dir.parent.parent
    brief_path = project_dir / "brief.json"

    if not brief_path.exists():
        raise FileNotFoundError(f"brief.json not found at {brief_path}")

    bundle = {
        "project": project_dir.name,
        "run_id": run_dir.name,
        "brief": json.loads(brief_path.read_text(encoding="utf-8")),
        "agent_outputs": []
    }

    for p in sorted(run_dir.glob("*.json")):
        if p.name == "90-synthesis.json":
            continue
        try:
            bundle["agent_outputs"].append(json.loads(p.read_text(encoding="utf-8")))
        except Exception as e:
            bundle["agent_outputs"].append({"file": p.name, "error": str(e)})

    synth = run_dir / "90-synthesis.json"
    if synth.exists():
        bundle["synthesis"] = json.loads(synth.read_text(encoding="utf-8"))

    out_path = run_dir / "bundle.json"
    out_path.write_text(json.dumps(bundle, indent=2), encoding="utf-8")
    print(f"Wrote {out_path}")

if __name__ == "__main__":
    main()
