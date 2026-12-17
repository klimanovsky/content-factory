# Automation

The factory can run on its own in GitHub Actions. You stay in the loop at exactly one point: approving each post. Nothing is ever published automatically; the factory is platform-agnostic and doesn't know your passwords.

```
 Sunday cron                                   you
     │                                          │
     ▼                                          │
 research ──► content/ideas/2026-12-20.md       │   (or push your own idea file)
     │                                          │
     ▼                                          │
 produce:  write ──► fact-check ──► rewrite? ──► visual ──► slot
           (fresh-context subagent, max 2 rewrite rounds)
     │
     ▼
 one pull request per post ──────────────────► merge   = approved
                                               /revise = rewrite on the same branch
                                               close   = drop it
     │
     ▼
 housekeeping: calendar.csv rebuilt on every merge; weekly report as an issue
     │
     ▼
 you post it wherever it goes, then:  python3 scripts/mark_published.py <slug> --url <link>
```

## Workflows

| File | Runs when | Uses AI | What it does |
|---|---|---|---|
| `.github/workflows/research.yml` | cron (Sunday 06:00 UTC), or by hand | yes | Writes an idea digest, commits it, starts `produce` |
| `.github/workflows/produce.yml` | after research; on a new file pushed to `content/ideas/`; or by hand | yes | Drafts the top N ideas, fact-checks in a loop, opens one PR per post |
| `.github/workflows/revise.yml` | a `/revise ...` comment or a "Request changes" review on a draft PR | yes | Rewrites the draft on its branch and replies on the PR |
| `.github/workflows/housekeeping.yml` | every merge into `content/`; weekly cron | no | Rebuilds the calendar; files the weekly report |

The agent's instructions for each run are plain Markdown in `automation/prompts/`. They don't depend on any vendor.

## Turning it on

1. **Configure the factory first** (run `setup`). Unattended runs refuse to work on template settings.
2. **Add a credential** as a repository secret (Settings → Secrets and variables → Actions → Secrets):
   - `ANTHROPIC_API_KEY` (pay per use, from the Claude Console), or
   - `CLAUDE_CODE_OAUTH_TOKEN` (uses your Claude subscription; create it with `claude setup-token`).
3. **Install the [Claude GitHub App](https://github.com/apps/claude)** on the repository. The action uses it to authenticate.
4. **Let Actions open pull requests:** Settings → Actions → General → Workflow permissions → check *Allow GitHub Actions to create and approve pull requests*.
5. **Flip the switch:** Settings → Secrets and variables → Actions → Variables → add `FACTORY_ENABLED` = `true`.
6. Optional: Actions → *Factory · research* → *Run workflow* to try it right away.

## Safeguards

| Guard | Where | Default |
|---|---|---|
| Master switch | repo variable `FACTORY_ENABLED` | off; anything but `true` stops every AI workflow |
| Weekly budget | `config/automation.yaml` → `weekly_budget_usd` | $20; runs are skipped once the last 7 days of `usage/usage.csv` reach it |
| Per-run spend cap | `max_budget_usd_per_run` (passed as `--max-budget-usd`) | $4 |
| Per-run turn cap | `max_turns_research / produce / revise` | 40 / 120 / 40 |
| Fact-check loop | `max_rewrite_rounds` | 2; after that the PR opens as a draft titled "❌ Fact-check failed" |
| Revisions per post | `max_revisions_per_post` | 5 |
| Wall clock | `timeout-minutes` in each workflow | 30–60 min |
| No overlap | `concurrency: content-factory` | one AI run at a time |
| Who can trigger `/revise` | owner, members, collaborators only | — |
| What the agent may touch | prompt rules + `--allowedTools` (no shell except `post_stats.py`) | drafts and idea status lines only |
| Publishing | not implemented, on purpose | — |

Spend comes from the agent's own estimate, which can differ from your bill. Leave headroom.

## Every run is logged

`usage/usage.csv` gets one row per AI run: time, workflow, run id, estimated cost, turns. The weekly report (an issue every Thursday 07:00 UTC) sums it up next to what was approved and published. If tokens were spent and nothing shipped, it says so.

## Schedules

Cron in GitHub Actions is always UTC. Edit the `cron:` lines in `research.yml` and `housekeeping.yml`. Examples: Sunday 08:00 in Israel (winter) = `0 6 * * 0`; Monday 07:00 in Berlin (winter) = `0 6 * * 1`.
GitHub pauses scheduled workflows in public repositories after 60 days without activity; any commit wakes them up.

## Other agents

The workflows call Claude Code through `anthropics/claude-code-action`. To use another agent, replace the one step named "Run the researcher" / "Write, fact-check..." / "Revise" with that agent's CLI or action, and give it the same prompt text. The prompts, skills, scripts and safeguards stay the same. `usage_log.py` reads Claude Code's result format; other agents are logged without cost.

## Adding your own idea

Write a file in `content/ideas/` in the digest format (see `skills/research-topics/SKILL.md`) and push it to `main`. `produce` picks it up.
