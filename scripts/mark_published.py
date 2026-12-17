#!/usr/bin/env python3
"""Mark a post as published after you've posted it by hand.

    python3 scripts/mark_published.py <slug> --url https://... [--date YYYY-MM-DD]

Moves content/drafts/<slug>/ to content/published/<date>-<slug>/, sets
status, url and published date in meta.yaml, and rebuilds the calendar.
A post that went to several channels can carry several URLs: run once per URL
with --url, the later ones are added as url_2, url_3...
"""
import argparse
import datetime as dt
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from calendar_sync import read_meta, set_meta  # noqa: E402


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("slug")
    p.add_argument("--url", default="")
    p.add_argument("--date", default=dt.date.today().isoformat())
    a = p.parse_args()

    src = ROOT / "content" / "drafts" / a.slug
    existing = sorted((ROOT / "content" / "published").glob(f"*-{a.slug}"))
    if src.is_dir():
        dst = ROOT / "content" / "published" / f"{a.date}-{a.slug}"
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
    elif existing:
        dst = existing[-1]
    else:
        sys.exit(f"error: no draft or published post named {a.slug}")

    meta = dst / "meta.yaml"
    if not meta.exists():
        meta.write_text(f"slug: {a.slug}\n", encoding="utf-8")
    set_meta(meta, "status", "published")
    set_meta(meta, "published", a.date)
    if a.url:
        m = read_meta(meta)
        key, n = "url", 1
        while m.get(key):
            n += 1
            key = f"url_{n}"
        set_meta(meta, key, a.url)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "calendar_sync.py")], check=True)
    print(f"published: {dst.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
