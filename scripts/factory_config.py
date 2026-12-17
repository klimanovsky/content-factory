#!/usr/bin/env python3
"""Read config/automation.yaml and check the weekly budget, for GitHub Actions.

    python3 scripts/factory_config.py            # prints key=value lines
    python3 scripts/factory_config.py --github   # also writes them to $GITHUB_OUTPUT

Adds `today`, and `over_budget=true|false` and `spent_7d=<usd>` from usage/usage.csv.
Standard library only; understands flat `key: value` YAML.
"""
import csv
import datetime as dt
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def flat_yaml(path: Path) -> dict:
    out = {}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split(" #", 1)[0].rstrip()
        if not line or line.lstrip().startswith("#") or line.startswith((" ", "\t", "-")):
            continue
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def spent_last_7_days() -> float:
    log = ROOT / "usage" / "usage.csv"
    if not log.exists():
        return 0.0
    since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=7)
    total = 0.0
    with log.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                when = dt.datetime.fromisoformat(row["timestamp"])
                if when >= since:
                    total += float(row.get("cost_usd") or 0)
            except (KeyError, ValueError):
                continue
    return round(total, 2)


def main() -> int:
    cfg = flat_yaml(ROOT / "config" / "automation.yaml")
    spent = spent_last_7_days()
    limit = float(cfg.get("weekly_budget_usd") or 0)
    cfg["spent_7d"] = f"{spent:.2f}"
    cfg["today"] = dt.date.today().isoformat()
    cfg["over_budget"] = "true" if limit and spent >= limit else "false"
    lines = [f"{k}={v}" for k, v in cfg.items() if k not in ("version", "updated")]
    print("\n".join(lines))
    if "--github" in sys.argv and os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
