#!/usr/bin/env python3
"""Quick checks for a post draft.

    python3 scripts/post_stats.py content/drafts/<slug>/post.md
    python3 scripts/post_stats.py --bold "Title to convert to Unicode bold"

Reports: body word count (without title, hashtags and first comment),
paragraphs longer than two lines, banned phrases from config/voice.md.
Standard library only.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WRAP = 110  # characters per line in the LinkedIn desktop feed, roughly


def to_bold(s: str) -> str:
    out = []
    for ch in s:
        if "A" <= ch <= "Z":
            out.append(chr(0x1D5D4 + ord(ch) - ord("A")))
        elif "a" <= ch <= "z":
            out.append(chr(0x1D5EE + ord(ch) - ord("a")))
        elif "0" <= ch <= "9":
            out.append(chr(0x1D7EC + ord(ch) - ord("0")))
        else:
            out.append(ch)
    return "".join(out)


def banned_phrases() -> list[str]:
    voice = ROOT / "config" / "voice.md"
    if not voice.exists():
        return []
    text = voice.read_text(encoding="utf-8")
    m = re.search(r"^## Banned phrases\s*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        return []
    return [l[2:].strip() for l in m.group(1).splitlines() if l.startswith("- ")]


def main() -> int:
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 1
    if args[0] == "--bold":
        print(to_bold(" ".join(args[1:])))
        return 0

    text = Path(args[0]).read_text(encoding="utf-8")
    text = re.split(r"^---\s*$", text, maxsplit=1, flags=re.M)[0]   # drop first comment
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    if not paras:
        print("empty post")
        return 1
    title, body = paras[0], paras[1:]
    body = [p for p in body if not all(w.startswith("#") for w in p.split())]

    words = sum(len(re.findall(r"[\w'’-]+", p)) for p in body)
    print(f"title: {title}")
    print(f"body words: {words}")

    long = [p for p in body if len(p) > 2 * WRAP]
    for p in long:
        print(f"long paragraph ({len(p)} chars): {p[:60]}...")

    low = text.lower()
    hits = [b for b in banned_phrases() if b.lower() in low]
    for b in hits:
        print(f"banned phrase: {b}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
