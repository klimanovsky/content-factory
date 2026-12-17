# Content Factory

A portable, file-based content pipeline for AI agents. Research topics, write a post in the author's voice, fact-check it against primary sources, pick a visual, put it on a calendar.

No framework, no server, no vendor lock-in. Everything is Markdown and YAML in a git repo. Skills follow the open [Agent Skills](https://agentskills.io) `SKILL.md` format, and `AGENTS.md` is the entry point any coding agent can read.

## The newsroom, mapped to files

| Role | Where it lives | Why this shape |
|---|---|---|
| Researcher (media scan, cross-media topic transfer) | `skills/research-topics` | Runs on a schedule, outputs a digest |
| Writer + proofreader + style editor | `skills/write-post` | One pass over one text. Three agents would just pass the same draft around |
| Fact-checker | `skills/fact-check` + `agents/fact-checker.md` | The only role that needs a fresh context: it sees the draft and the sources, not the writer's reasoning |
| Art director | `config/visual-style.md` | A document, written once, not an agent |
| Photo editor | `skills/pick-visual` | Finds a real artifact or makes one by the style guide |
| Managing editor + social media | `skills/plan-calendar` | Calendar, slots, where to promote |
| Onboarding | `skills/setup` | Interview that writes `config/` |

## Quick start

1. Clone the repo and open it in your agent (Claude Code, Codex, Cursor, Copilot, Gemini CLI...).
2. Link the skills where your agent looks for them:
   ```sh
   ./scripts/link-skills.sh            # .claude/skills, .agents/skills, .github/skills, .cursor/skills
   ```
3. Run the setup interview: say **"run setup"** (or `/setup` in Claude Code). Every question can be skipped.
4. Then: "research topics for this week", "write a post about #2", "fact-check the draft", "plan next week". Or switch on the automation below.

`config/` ships as blank templates with sensible defaults. To see what a filled-in factory looks like, open `examples/linkedin-demo/`: a fictional author, fictional sources and one LinkedIn post taken through every step, from the idea digest to the fact-check that catches a mistake.

## Automation

The factory can run unattended in GitHub Actions: a weekly cron researches topics, drops a digest into `content/ideas/`, and that kicks off writing, an isolated fact-check (up to 2 rewrite rounds), a visual and a calendar slot. Each post arrives as a pull request. **Merge = approved. Comment `/revise ...` = rewrite. Close = drop.** Publishing stays manual, on any platform you use.

It ships switched off. Guards: a master switch, a weekly budget, per-run spend and turn caps, one run at a time, and a weekly report. Setup and details: [`docs/automation.md`](docs/automation.md).

## Settings and versioning

All settings live in `config/`. Each file carries a `version:` number in its header.

`setup` never overwrites a settings file in place. It writes through `scripts/apply_config.py`, which:

1. copies the current file to `.backups/config/<name.ext>.v<version>.bak` (e.g. `.backups/config/voice.md.v3.bak`),
2. writes the new content with `version` bumped by one and today's date,
3. appends a line to `CHANGELOG.md`.

Backups live in a separate folder on purpose: skills never read `.backups/`, so an old version can't sneak back in as the current rules.

### Restoring an old version

Tell the agent "restore voice to version 3", or run:

```sh
python3 scripts/apply_config.py config/voice.md --restore 3
```

The current file is backed up first (say, as `voice.md.v5.bak`), the v3 content goes back to `config/voice.md`, and it becomes v6 with a changelog line. Nothing is overwritten, and a restore can itself be undone.

Restoring by hand also works: copy `.backups/config/voice.md.v3.bak` to `config/voice.md`, dropping the `.v3.bak` tail. Skills read settings only by their exact names listed in `AGENTS.md`, so a file under any other name, like `voice.md.v3.bak` or `voice-old.md` in `config/`, is simply ignored. Hand-copying skips the backup of the current version, though, so prefer the command.

If you use git, history is there as well. The `.bak` files are for people who don't.

## What is portable and what isn't

Portable: rules, voice, sources, skills, scripts, the calendar. They are plain files.

Not portable, by nature: web search, scheduled runs, and publishing. The skills say what they need ("search the web for...") and degrade gracefully when a tool is missing. Scheduling ships as GitHub Actions workflows (see Automation); swapping the agent inside them is one step per workflow.

Publishing stays manual on purpose: the last click is yours.

## Layout

```
AGENTS.md            pipeline, roles, rules for every agent
CLAUDE.md            points Claude Code to AGENTS.md
config/              the author: voice, channels, sources, fact policy, visuals, schedule
skills/              one folder per role, SKILL.md inside
agents/              prompt for the isolated fact-checker
scripts/             deterministic helpers: config versioning, calendar, budget, reports
automation/prompts/  instructions for unattended runs
.github/workflows/   research, produce, revise, housekeeping
docs/                automation guide
content/             ideas/ drafts/ published/ calendar.csv (generated)
usage/               one row per AI run, for budgets and reports
author-examples/     your own texts, saved by setup
examples/            a fully worked, fictional demo (linkedin-demo/)
.backups/            numbered .bak copies of old settings (never read by skills)
CHANGELOG.md         settings history
```

## License

MIT, see `LICENSE`.
