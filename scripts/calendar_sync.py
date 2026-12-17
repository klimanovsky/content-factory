#!/usr/bin/env python3
"""Rebuild content/calendar.csv from the meta.yaml of every draft and published post.

    python3 scripts/calendar_sync.py            # rebuild the calendar
    python3 scripts/calendar_sync.py --approve  # also mark drafts on this branch as approved

The calendar is generated, so parallel pull requests never conflict on it.
On the default branch every draft arrived through a merged pull request,
which is why the housekeeping workflow runs this with --approve there.
Ideas waiting in content/ideas/ are not listed.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["date", "time", "timezone", "channels", "slug", "title", "status", "url"]


def read_meta(path: Path) -> dict:
    meta = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if ":" in line and not line.startswith((" ", "#", "-")):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    return meta


def set_meta(path: Path, key: str, value: str) -> None:
    text = path.read_text(encoding="utf-8")
    if re.search(rf"^{key}:", text, re.M):
        text = re.sub(rf"^{key}:.*$", f"{key}: {value}", text, count=1, flags=re.M)
    else:
        text = text.rstrip("\n") + f"\n{key}: {value}\n"
    path.write_text(text, encoding="utf-8")


def main() -> int:
    approve = "--approve" in sys.argv
    rows = []
    for folder, default_status in (("drafts", "review"), ("published", "published")):
        for meta_path in sorted((ROOT / "content" / folder).glob("*/meta.yaml")):
            m = read_meta(meta_path)
            status = m.get("status", default_status)
            if folder == "drafts" and approve and status in ("review", "factcheck-failed"):
                set_meta(meta_path, "status", "approved")
                status = "approved"
            if folder == "published":
                status = "published"
            slot = m.get("slot", "")
            date, _, time = slot.partition(" ")
            rows.append({
                "date": date, "time": time, "timezone": m.get("timezone", ""),
                "channels": " ".join(m.get("channels", "").strip("[]").replace(",", " ").split()),
                "slug": m.get("slug", meta_path.parent.name), "title": m.get("title", ""),
                "status": status, "url": m.get("url", ""),
            })
    rows.sort(key=lambda r: (r["date"] or "9999", r["time"]))
    out = ROOT / "content" / "calendar.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"calendar: {len(rows)} posts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
