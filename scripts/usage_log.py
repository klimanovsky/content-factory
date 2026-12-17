#!/usr/bin/env python3
"""Append one agent run to usage/usage.csv.

    python3 scripts/usage_log.py <workflow> <run_id> [execution_file]

Reads cost and turns from the agent's JSON execution log if one is given
(Claude Code writes a final {"type": "result", "total_cost_usd": ..., "num_turns": ...}).
Other agents: pass no file and the row is logged with empty cost.
"""
import csv
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["timestamp", "workflow", "run_id", "cost_usd", "turns", "result"]


def find_result(obj):
    if isinstance(obj, dict):
        if obj.get("type") == "result":
            return obj
        for v in obj.values():
            r = find_result(v)
            if r:
                return r
    elif isinstance(obj, list):
        for v in reversed(obj):
            r = find_result(v)
            if r:
                return r
    return None


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 1
    workflow, run_id = sys.argv[1], sys.argv[2]
    cost = turns = result = ""
    if len(sys.argv) > 3 and Path(sys.argv[3]).is_file():
        text = Path(sys.argv[3]).read_text(encoding="utf-8")
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            data = [json.loads(l) for l in text.splitlines() if l.strip().startswith("{")]
        r = find_result(data) or {}
        cost = r.get("total_cost_usd", "")
        turns = r.get("num_turns", "")
        result = r.get("subtype", "")
    log = ROOT / "usage" / "usage.csv"
    log.parent.mkdir(exist_ok=True)
    new = not log.exists()
    with log.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow({
            "timestamp": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "workflow": workflow, "run_id": run_id,
            "cost_usd": cost, "turns": turns, "result": result,
        })
    print(f"logged {workflow} run {run_id}: ${cost or '?'} in {turns or '?'} turns")
    return 0


if __name__ == "__main__":
    sys.exit(main())
