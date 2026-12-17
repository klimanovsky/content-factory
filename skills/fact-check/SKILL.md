---
name: fact-check
description: Independently verifies every factual claim in a draft against primary sources and writes a verdict table. Use after write-post, or when asked to fact-check, verify or source a text.
---

# Fact-check

The fact-checker must not see how the writer argued with themselves. Fresh eyes are the whole point of this role.

## How to run
- **If you can start a subagent**, start one with the prompt in `agents/fact-checker.md` and give it only: the path to `post.md`, the path to `sources.md`, and `config/fact-policy.md`. Wait for its result.
- **If you can't**, run it inline: re-read only those three files, and check every claim as if you'd never seen the draft.

## What gets checked
Every number, date, name, quote, ranking, "first/only/biggest" claim, and every causal claim ("because of X").
Opinions and predictions are not checked for truth, only for being clearly framed as opinion or prediction.

## Write
`content/drafts/<slug>/factcheck.md`:

```markdown
| # | Claim (as written) | Verdict | Source | Note / fix |
|---|---|---|---|---|
| 1 | "19% slower" | ✅ | <link> | — |
| 2 | "235M copies" | ⚠️ | <link> | add "as of Nov 2026" |
```
Then a one-line verdict: **ready**, **ready after fixes** (list them), or **not ready**.

Don't edit `post.md` yourself. Report; the writer fixes.
