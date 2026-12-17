#!/usr/bin/env python3
"""Write a Markdown report of the last 7 days: spend, runs, posts.

    python3 scripts/weekly_report.py > report.md

Reads usage/usage.csv, content/ideas/, content/drafts/*/meta.yaml and
content/published/. Pull request numbers are added by the workflow.
"""
import csv
import datetime as dt
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from calendar_sync import read_meta  # noqa: E402
from factory_config import flat_yaml  # noqa: E402


def main() -> int:
    now = dt.datetime.now(dt.timezone.utc)
    since = now - dt.timedelta(days=7)
    runs, cost, turns = {}, 0.0, 0
    log = ROOT / "usage" / "usage.csv"
    if log.exists():
        for row in csv.DictReader(log.open(encoding="utf-8")):
            try:
                if dt.datetime.fromisoformat(row["timestamp"]) < since:
                    continue
            except (KeyError, ValueError):
                continue
            runs[row["workflow"]] = runs.get(row["workflow"], 0) + 1
            cost += float(row.get("cost_usd") or 0)
            turns += int(row.get("turns") or 0)
    limit = flat_yaml(ROOT / "config" / "automation.yaml").get("weekly_budget_usd", "?")

    ideas = [p for p in (ROOT / "content" / "ideas").glob("*.md")
             if dt.datetime.fromtimestamp(p.stat().st_mtime, dt.timezone.utc) >= since]
    drafts = [read_meta(p) for p in (ROOT / "content" / "drafts").glob("*/meta.yaml")]
    published = [read_meta(p) for p in (ROOT / "content" / "published").glob("*/meta.yaml")]
    published = [m for m in published if m.get("published", "") >= since.date().isoformat()]

    print(f"## Content factory — week ending {now.date().isoformat()}\n")
    print(f"**Spend:** ${cost:.2f} of ${limit} weekly budget, {turns} agent turns\n")
    print("**Runs:** " + (", ".join(f"{k} ×{v}" for k, v in sorted(runs.items())) or "none") + "\n")
    print(f"**Idea digests:** {len(ideas)}\n")
    print(f"**Approved, waiting to be posted:** {sum(1 for d in drafts if d.get('status') == 'approved')}")
    for d in drafts:
        if d.get("status") == "approved":
            print(f"- {d.get('slot', 'no slot')} · {d.get('title', d.get('slug'))}")
    print(f"\n**Published this week:** {len(published)}")
    for m in published:
        print(f"- {m.get('published')} · {m.get('title', m.get('slug'))} {m.get('url', '')}")
    if runs and not published:
        print("\nSpent tokens, shipped nothing. Worth a look.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
