# Demo: one LinkedIn post through the whole factory

> **Everything in this folder is fictional.** The author, the companies, the outage, the numbers and the sources are made up to illustrate the pipeline. Source links use the reserved `.example` domain and lead nowhere.

The demo author is **Morgan Vale**, a staff platform engineer who writes dry, ironic LinkedIn posts about reliability. This folder shows what the factory produces at each step, so you can see the shape of the files before running it on your own settings.

| Step | Skill | Output here |
|---|---|---|
| 0. Setup | `setup` | `config/` — Morgan's filled-in settings (compare with the blank templates in the repo's `config/`) |
| 1. Research | `research-topics` | `content/ideas/2026-02-15.md` |
| 2. Write | `write-post` | `content/drafts/retry-storm/post.md`, `sources.md` |
| 3. Fact-check | `fact-check` | `content/drafts/retry-storm/factcheck.md` (catches one mistake) |
| 4. Visual | `pick-visual` | `content/drafts/retry-storm/visual.md` |
| 5. Calendar | `plan-calendar` | `content/calendar.csv` |

To try the pipeline on this persona, copy `config/` over the repo's `config/` and ask your agent to "write a post about idea #2 from examples/linkedin-demo/content/ideas/2026-02-15.md".
