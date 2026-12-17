---
name: research-topics
description: Scans the author's media and adjacent media for fresh topics and writes a digest of 5-7 post ideas with angles and primary sources. Use when asked for topics, ideas, what to write about this week, or on the weekly scheduled run.
---

# Research topics (the researcher)

## Read
`config/author.md`, `config/channels.yaml`, `config/sources.yaml`, `config/voice.md` (sections Angle generators, Hook types), `config/story-bank.md`, and the file names in `content/published/` (to avoid repeats).

## Do
1. Scan every `watch` source for items from the last `freshness_hours`. Needs web search or fetch; if you have neither, say so and ask the user to paste links.
2. Scan `borrow_from` sources for trends that could move to the author's channel. The question is always: "what does this look like from the author's niche?"
3. For each candidate, never retell the news. Find one of: the second-order effect, the historical rhyme ("this already happened in 1997"), who quietly wins, what the infra bill says.
4. Find at least one primary source per idea, or mark it ❓.
5. Add 1–2 evergreen ideas from `config/story-bank.md` that aren't used yet.
6. Keep 5–7 ideas. Rank by: exact-number hook available > primary source available > freshness.

## Write
`content/ideas/YYYY-MM-DD.md`:

```markdown
# Ideas — YYYY-MM-DD

## 1. <working title>
- Hook (draft): <one line, paradox or numeric contrast>
- Angle: <second-order effect / historical rhyme / follow the money ...>
- Why now: <news item + date, or "evergreen">
- Primary source: <link> (✅ / ❓)
- Fits: <channel>, <light end-of-week? yes/no>
```

Then tell the user the top 3 in one line each and the file path.
