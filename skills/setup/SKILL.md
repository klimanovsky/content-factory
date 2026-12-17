---
name: setup
description: Onboarding interview for the content factory. Asks the author about voice, examples, sources, facts, visuals, schedule and promotion, every question skippable, then rewrites config/ with numbered .bak backups of the previous versions. Also restores an old version of a settings file. Use on first run, when config/author.md says status template, when the user wants to change their style, sources or schedule, or to roll a setting back.
---

# Setup: the onboarding interview

You interview the author and turn the answers into the files in `config/`. You can run on an empty factory or on one that is already configured. On a re-run, skipping a question keeps the current answer.

## Ground rules

- **Every question can be skipped.**
  - If you have a multiple-choice question tool (in Claude Code: `AskUserQuestion`), ask each question through it and always include an option labeled **Skip** (on a re-run: **Skip — keep current**). Offer 2–3 likely answers as the other options; the tool lets the user type their own.
  - Without such a tool, ask in plain text and end every question with: *(type `skip` or `-` to skip)*.
- **One question at a time.** Short. Show the current value first if there is one (one or two lines, not the whole file).
- Ask in the user's language. Write the config files in English unless the author asks otherwise.
- Don't invent answers. A skipped question leaves the file as it is (or, on first run, leaves the template text).
- The user can say **stop** at any point. Then go straight to the summary step with what you have.
- **Never read `.backups/`.**

## Step 1. Read the current state

Read every file in `config/`. Note each file's `version`. If `config/author.md` says `status: template`, this is a first run.

Tell the user in two lines what's about to happen: about 12 questions, each skippable, nothing is written until they confirm at the end, old versions are kept as numbered `.bak` backups.

## Step 2. Interview

Ask the questions in `skills/setup/questions.md`, in order. Each question names the file and section it feeds. Keep a running list of answers in memory; don't write files yet.

Follow-ups: at most one per question, only when the answer is too vague to write a rule from ("make it fun" → "fun like deadpan, or fun like puns?").

When the user gives example texts (question 3), analyze them yourself: hook types, sentence length, paragraph length, humor style, recurring moves. Turn that into concrete rules for `voice.md`, and save the texts under `author-examples/<slug>.md`.

## Step 3. Draft the new files

For each config file that has at least one non-skipped answer:

1. Start from the current file.
2. Change only the sections the answers touch. Keep everything else word for word.
3. Write the full new content to a temp file, e.g. `/tmp/cf-setup/voice.md`. Keep the existing header block; the script sets `version` and `updated` itself.
4. On a first run, also set `status: configured` in `config/author.md`.

Files with no answers are not touched and get no new version.

## Step 4. Summary and confirmation

Show the user, per file: what changes, in a few bullets (not the whole file). Ask once: **Apply / Change something / Cancel**. Same skip rules: with a question tool, these are buttons.

- Change something → ask what, adjust, show the summary again.
- Cancel → delete the temp files, write nothing.

## Step 5. Apply

For each changed file, run:

```sh
python3 scripts/apply_config.py config/<file> /tmp/cf-setup/<file> --note "setup: <one-line summary>"
```

The script copies the current file to `.backups/config/<name.ext>.v<old-version>.bak` (e.g. `voice.md.v3.bak`), writes the new one with `version + 1` and today's date, and appends a line to `CHANGELOG.md`. Never copy or rename backup files by hand.

If Python isn't available, do the same three things by hand, exactly: copy to `.backups/config/<name.ext>.v<N>.bak` where N is the current version, write the new file with `version: N+1` and today's date, append `- YYYY-MM-DD config/<file> vN → vN+1: <note>` to `CHANGELOG.md`.

## Step 6. Report

One short message: which files changed and their new versions, where the backups are, and the next useful command ("research topics for this week").

## Restoring an old version

When the user asks to go back ("restore voice to version 3", "undo the last setup"):

1. List what exists: file names in `.backups/config/` for that setting, plus the matching `CHANGELOG.md` lines so the user sees what each version was. This is the one case where you may list `.backups/`; don't treat its contents as rules.
2. Confirm which version (same Skip/Cancel rules).
3. Run `python3 scripts/apply_config.py config/<file> --restore <N>`. It backs up the current file, puts version N back at the file's own path, gives it the next version number, and logs it.
4. Report the new version number.

Never leave a restored copy under another name in `config/`: skills read only the exact paths in `AGENTS.md`.

## Re-running for one thing

If the user asks to change one area ("update my sources", "new hashtag rules"), ask only the questions for that area, then do steps 3–6.
