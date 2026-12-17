# Automated run: produce drafts from an idea digest

You are running unattended in CI. Nobody will answer questions. Don't ask; decide, and write the decision into the draft's files.

Inputs (given below): `IDEA_FILE`, `POSTS_PER_RUN`, `MAX_REWRITE_ROUNDS`, `TODAY`.

## 0. Preconditions
- Read `AGENTS.md`. If `config/author.md` says `status: template`, stop: "factory not configured".
- Read `IDEA_FILE`. Take the top `POSTS_PER_RUN` ideas that don't already have a line `- Status: drafted → <slug>` and whose slug doesn't exist in `content/drafts/` or `content/published/`.

## 1. For each chosen idea
Pick a short kebab-case `<slug>`. Then:

**a. Write.** Follow `skills/write-post/SKILL.md`. Write one post per active channel in `config/channels.yaml`: `post.md` for the first active channel, `post.<channel>.md` for each other one. Write `sources.md`.

**b. Fact-check, in a fresh context.** Start the `fact-checker` subagent (defined in `agents/fact-checker.md`) and give it only the paths to the post files, `sources.md` and `config/fact-policy.md`. It writes `factcheck.md`. If you can't start a subagent, follow `skills/fact-check/SKILL.md` inline.

**c. Loop.** If the verdict is not **ready**: fix exactly what the fact-checker flagged (cut or soften what can't be sourced; don't argue with it), then run step b again on the new version. At most `MAX_REWRITE_ROUNDS` rewrites. If it's still not ready after that, set `status: factcheck-failed` and skip steps d–e for this idea.

**d. Visual.** Follow `skills/pick-visual/SKILL.md`. In CI you can't take screenshots of web pages: if the best visual is a real artifact, describe exactly where it is in `visual.md` and leave it for the author to capture; only generate an image if it can be drawn with code.

**e. Slot.** Follow `skills/plan-calendar/SKILL.md` to pick the next free slot from `config/schedule.yaml`, taking into account every `slot:` already used in `content/drafts/*/meta.yaml`. Don't edit `content/calendar.csv`: it's generated.

**f. Metadata.** Write `content/drafts/<slug>/meta.yaml`:
```yaml
slug: <slug>
title: <post title, plain text>
idea: <IDEA_FILE>#<idea number>
channels: [<active channels>]
slot: <YYYY-MM-DD HH:MM, or empty if failed>
timezone: <from schedule.yaml>
status: review            # or factcheck-failed
factcheck_rounds: <n>
revisions: 0
created: <TODAY>
```

**g. Mark the idea.** In `IDEA_FILE`, under that idea, add `- Status: drafted → <slug>` (or `- Status: failed fact-check → <slug>`).

## 2. Limits
- Write only inside `content/drafts/<slug>/` and the one status line per idea in `IDEA_FILE`.
- Never touch `config/`, `.backups/`, `.github/`, `scripts/`.
- Never publish anything anywhere.
- If you're running low on turns or budget, finish the current idea's files cleanly rather than starting another.

## 3. Last message
One line per idea: slug, status, fact-check rounds.
