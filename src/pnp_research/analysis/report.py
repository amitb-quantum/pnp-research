"""Recompute outcome counts from raw result files."""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def main() -> None:
    raw = ROOT / "results" / "raw"
    files = sorted(raw.glob("*.json"))
    if not files:
        raise SystemExit("no raw results; run make baseline first")
    summary: dict[str, list[dict[str, object]]] = {"files": []}
    for path in files:
        payload = json.loads(path.read_text(encoding="utf-8"))
        outcomes: Counter[str] = Counter()
        for record in payload.get("records", []):
            for solver in record.get("solvers", []):
                outcomes[str(solver.get("outcome"))] += 1
        if "falsified" in payload:
            outcomes["H002_falsified=" + str(payload["falsified"])] += 1
        entry = {
            "file": path.name,
            "experiment_id": payload.get("experiment_id"),
            "git_commit": payload.get("git_commit"),
            "outcome_counts": dict(outcomes),
        }
        summary["files"].append(entry)
    text = json.dumps(summary, indent=2) + "\n"
    destination = ROOT / "results" / "processed" / "outcome_counts.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
