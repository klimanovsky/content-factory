---
name: write-post
description: Writes a post in the author's voice from an idea, a link or a rough thought, with sources, then does the proofreading and style pass. Use when asked to write, draft, rewrite, shorten or punch up a post.
---

# Write post (writer, proofreader and style editor in one pass)

One pass over one text. The roles are a checklist, not separate agents.

## Read
`config/author.md`, `config/voice.md`, `config/channels.yaml` (the target channel), `config/fact-policy.md`, the idea (from `content/ideas/` or the user), and 1–2 of the author's own posts (the ones `setup` saved) for tone. Never use `examples/linkedin-demo/`: it's fictional.

## 1. Writer
- Pick one idea and one hook type from `voice.md`. If the user's idea has two ideas in it, say which one you took.
- Research the facts. Primary sources first (`fact-policy.md`). Write every claim with its source into `sources.md` as you go, not afterwards.
- Draft to the structure in `voice.md`: title → hook → fact → twist → backend moral → punchline → hashtags.

## 2. Proofreader
- Run `python3 scripts/post_stats.py content/drafts/<slug>/post.md`. It reports word count (body only), long paragraphs, and banned phrases from `voice.md`.
- Fix: grammar, rhythm, anything that reads like a translation, repeated words, paragraphs over two lines.

## 3. Style editor
Check against `voice.md` line by line. The usual misses:
- Warm-up before the hook.
- The joke explained after it landed.
- Rounded numbers where the source has an exact one.
- Speculation written as a claim.
- Irony aimed at a person instead of a system.
- Ending with a call to action instead of a punchline or a question.
- Time words that clash with `config/author.md` (e.g. the author's end of week).

## Write
One post per target channel: `content/drafts/<slug>/post.md` for the first channel, `post.<channel>.md` for each other one (e.g. `post.telegram.md`), each in that channel's format from `config/channels.yaml`. A post file looks like:
```markdown
<Title in Unicode bold>

<body>

#Tag1 #Tag2 #Tag3

---
First comment:
<source names and links, optional aside>
```
`content/drafts/<slug>/meta.yaml`: slug, title, channels, status (see `automation/prompts/produce.md` for the fields).
`content/drafts/<slug>/sources.md`: every factual claim in the post, the exact wording used, the source link, and the quote or number from the source.

## Then
Hand off to `fact-check`. Show the user the post text in full, the word count, and any rule you broke on purpose (and why).
When the user asks for edits, change only what they asked and show the full text again.
