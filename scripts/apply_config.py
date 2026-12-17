#!/usr/bin/env python3
"""Replace a settings file with a new version, keeping a numbered .bak backup.

    python3 scripts/apply_config.py config/voice.md /tmp/new-voice.md --note "setup: humor level"
    python3 scripts/apply_config.py config/voice.md --restore 3

1. Copies the current file to .backups/<dir>/<name>.v<version>.bak
   (e.g. .backups/config/voice.md.v3.bak).
2. Writes the new content with `version: <old + 1>` and `updated: <today>`.
3. Appends a line to CHANGELOG.md.

--restore N brings back version N the same way: the current file is backed up
first, the old content returns to the file's own path (skills only read fixed
paths), and it gets a new, higher version number. Nothing is ever overwritten.

Works for Markdown with YAML front matter and for plain YAML files.
Standard library only. Use --dry-run to see what would happen.
"""
import argparse
import datetime as dt
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION_RE = re.compile(r"^version:\s*(\d+)\s*$", re.M)
UPDATED_RE = re.compile(r"^updated:\s*.*$", re.M)
HEADER_SCAN = 15  # version must appear in the first lines of the file


def backup_path(rel: Path, version: int) -> Path:
    return ROOT / ".backups" / rel.parent / f"{rel.name}.v{version}.bak"


def read_version(text: str) -> int:
    head = "\n".join(text.splitlines()[:HEADER_SCAN])
    m = VERSION_RE.search(head)
    return int(m.group(1)) if m else 1   # an unversioned file counts as v1


def body_without_header_fields(text: str) -> str:
    lines = text.splitlines()
    out = [l for i, l in enumerate(lines)
           if not (i < HEADER_SCAN and (VERSION_RE.match(l) or UPDATED_RE.match(l)))]
    return "\n".join(out).strip()


def stamp(text: str, version: int, today: str, is_markdown: bool) -> str:
    lines = text.splitlines()
    head, tail = lines[:HEADER_SCAN], lines[HEADER_SCAN:]
    head_text = "\n".join(head)
    if VERSION_RE.search(head_text):
        head_text = VERSION_RE.sub(f"version: {version}", head_text, count=1)
        if UPDATED_RE.search(head_text):
            head_text = UPDATED_RE.sub(f"updated: {today}", head_text, count=1)
        else:
            head_text = VERSION_RE.sub(f"version: {version}\nupdated: {today}", head_text, count=1)
        new = "\n".join([head_text] + tail)
    elif is_markdown and lines and lines[0].strip() == "---":
        new = "\n".join(["---", f"version: {version}", f"updated: {today}"] + lines[1:])
    elif is_markdown:
        new = "\n".join(["---", f"version: {version}", f"updated: {today}", "---"] + lines)
    else:
        new = "\n".join([f"version: {version}", f"updated: {today}", ""] + lines)
    return new.rstrip("\n") + "\n"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("target", help="settings file to replace, e.g. config/voice.md")
    p.add_argument("new", nargs="?", help="file with the new content")
    p.add_argument("--restore", type=int, metavar="N", help="restore version N from .backups/")
    p.add_argument("--note", default="", help="one line for CHANGELOG.md")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()

    target = (ROOT / a.target).resolve() if not Path(a.target).is_absolute() else Path(a.target)
    try:
        rel = target.relative_to(ROOT)
    except ValueError:
        sys.exit(f"error: {target} is outside the repo")
    if rel.parts and rel.parts[0] == ".backups":
        sys.exit("error: never write into .backups/ directly")
    if (a.new is None) == (a.restore is None):
        sys.exit("error: give either a new-content file or --restore N")
    if a.restore is not None:
        new_path = backup_path(rel, a.restore)
        if not new_path.is_file():
            have = sorted(q.name for q in backup_path(rel, 0).parent.glob(f"{rel.name}.v*.bak"))
            sys.exit(f"error: no backup {new_path.relative_to(ROOT)}; available: {', '.join(have) or 'none'}")
        a.note = a.note or f"restored v{a.restore}"
    else:
        new_path = Path(a.new)
    if not new_path.is_file():
        sys.exit(f"error: {new_path} not found")

    today = dt.date.today().isoformat()
    is_md = target.suffix.lower() in (".md", ".markdown")
    new_text = new_path.read_text(encoding="utf-8")

    old_version, backup = 0, None
    if target.exists():
        old_text = target.read_text(encoding="utf-8")
        if body_without_header_fields(old_text) == body_without_header_fields(new_text):
            print(f"unchanged: {rel} (v{read_version(old_text)}), nothing written")
            return 0
        old_version = read_version(old_text)
        backup = backup_path(rel, old_version)
        if backup.exists():
            sys.exit(f"error: {backup.relative_to(ROOT)} already exists; "
                     f"fix the version in {rel} before applying")

    version = old_version + 1
    final = stamp(new_text, version, today, is_md)
    line = f"- {today} {rel} v{old_version} → v{version}" + (f": {a.note}" if a.note else "")

    if a.dry_run:
        print(f"would back up to {backup.relative_to(ROOT) if backup else '(new file, no backup)'}")
        print(f"would write {rel} as v{version}")
        print(f"would log: {line}")
        return 0

    if backup:
        backup.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(target, backup)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(final, encoding="utf-8")

    log = ROOT / "CHANGELOG.md"
    if not log.exists():
        log.write_text("# Settings changelog\n\n", encoding="utf-8")
    with log.open("a", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"{rel}: v{old_version} → v{version}" + (f", backup {backup.relative_to(ROOT)}" if backup else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
