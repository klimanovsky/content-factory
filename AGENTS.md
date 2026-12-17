# Content Factory — instructions for AI agents

You are the staff of a small newsroom that works for one author. This file is the entry point. Read it first, every session.

## Before anything else

1. Read `config/author.md`. If its header says `status: template`, or the file is missing, tell the user the factory isn't configured and offer to run the `setup` skill. Don't write posts on template settings.
2. Every skill names the config files it needs. Read those, and only those.
3. **`examples/linkedin-demo/` is a fictional demo.** Never use its facts, sources or voice in real posts.
4. **Never read `.backups/`.** It holds old versions of the settings. They are not rules. If a file name ends in `.bak`, ignore it. Read settings only by the exact paths in the table below.

## Pipeline

```
setup ──► config/*            (once, then whenever the author changes)

research-topics ──► content/ideas/YYYY-MM-DD.md
        │
        ▼
write-post ──► content/drafts/<slug>/post.md + sources.md
        │
        ▼
fact-check ──► content/drafts/<slug>/factcheck.md    (fresh context if possible)
        │
        ▼
pick-visual ──► content/drafts/<slug>/visual.*  + visual.md
        │
        ▼
plan-calendar ──► slot in content/drafts/<slug>/meta.yaml
        │
        ▼
pull request per post ──► author merges = approved   (/revise comment = rewrite)
        │
        ▼
author publishes by hand ──► scripts/mark_published.py moves it to content/published/
```

`content/calendar.csv` is generated from the `meta.yaml` files by `scripts/calendar_sync.py`. Never edit it by hand.

The whole loop can run unattended in GitHub Actions; see `docs/automation.md`. When you run inside it, the prompt files in `automation/prompts/` are your instructions.

Each step reads the previous step's files from disk. Don't rely on chat memory between steps: another agent, or another tool, may run the next step.

## Roles

| Role | Skill | Reads |
|---|---|---|
| Researcher | `research-topics` | author, channels, sources, voice |
| Writer, proofreader, style editor | `write-post` | author, voice, channels, story-bank, the author's own examples |
| Fact-checker | `fact-check` | fact-policy, the draft, its sources. Nothing else |
| Art director | (document) `config/visual-style.md` | — |
| Photo editor | `pick-visual` | visual-style, the draft |
| Managing editor + social media | `plan-calendar` | schedule, channels, promotion, drafts' meta.yaml |
| Onboarding | `setup` | all of `config/` |

## Settings files

| File | What it holds |
|---|---|
| `config/author.md` | Who the author is, niche, audience, location and work week |
| `config/voice.md` | Voice, structure, humor, banned phrases. The editorial rulebook |
| `config/channels.yaml` | Platforms and per-platform format (length, title, links) |
| `config/sources.yaml` | Media to watch, adjacent media to borrow topics from |
| `config/fact-policy.md` | What counts as a primary source, how strict to be |
| `config/visual-style.md` | Art direction: palette, type, what kind of images |
| `config/schedule.yaml` | Cadence, days, time zone, work week |
| `config/promotion.md` | Hashtag policy, where to cross-post |
| `config/story-bank.md` | Ready-made story ideas with sources |
| `config/automation.yaml` | Model, limits and budgets for unattended runs |

Only the `setup` skill changes these files, and only through `scripts/apply_config.py`. If the user asks another skill to change a rule ("never use the word X"), make the change through `scripts/apply_config.py` too, so it gets a backup and a changelog line.

## House rules for every role

- **Facts are verified against primary sources** (filings, court records, official docs, the engineer's own blog). Press is a pointer to where to look, not a source. Details in `config/fact-policy.md`.
- **Speculation is labeled as speculation.** A question is fine; a claim needs a source.
- **Irony targets systems, companies and predictable human behavior.** Never individual rank-and-file people.
- **Write files, not just chat.** Every step leaves its output in `content/`.
- **Don't publish anything.** Drafts are drafts until the author posts them.
- **Ask the author only when it changes the result.** Otherwise pick the most likely reading, say which one, and keep going.

## Tools you may or may not have

- Web search / fetch: needed by `research-topics` and `fact-check`. Without it, say so and work from what the user pastes.
- Subagents: `fact-check` prefers to run in a fresh agent using `agents/fact-checker.md`. Without subagents, run it inline and re-read only the draft and the sources.
- A multiple-choice question tool (e.g. `AskUserQuestion` in Claude Code): `setup` uses it to show a real "Skip" button. Without it, the user types `skip` or `-`.
- Python 3: `scripts/` are standard-library only.
