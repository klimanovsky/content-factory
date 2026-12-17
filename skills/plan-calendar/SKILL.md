---
name: plan-calendar
description: Plans when and where posts go out and keeps content/calendar.csv up to date. Use when asked to schedule a post, plan the week, see what's coming, or decide where to promote a post.
---

# Plan calendar (managing editor and social media)

## Read
`config/schedule.yaml`, `config/channels.yaml`, `config/promotion.md`, every `content/drafts/*/meta.yaml` and their `factcheck.md` verdicts.

## Do
1. Fill the next open slots from `schedule.yaml` (days, time, time zone). A slot is taken if any `meta.yaml` already has it. Only drafts whose fact-check says **ready** or **ready after fixes** (fixed) get a slot. Write the slot into the draft's `meta.yaml` (`slot: YYYY-MM-DD HH:MM`, `timezone:`).
2. Light, ironic posts go on the end-of-week slot (`end_of_week` in `schedule.yaml`). Heavier ones early in the week.
3. Never put two posts on the same idea in one week.
4. For each slot, write where to promote: first comment, hashtags (checked as currently active), cross-posts from `promotion.md`.
5. When the user says a post is published, run `python3 scripts/mark_published.py <slug> --url <link>`. It moves the folder to `content/published/` and rebuilds the calendar.

## Calendar
`content/calendar.csv` is generated from the `meta.yaml` files: never edit it by hand. Rebuild it with `python3 scripts/calendar_sync.py`.
Statuses: `review` (pull request open) · `factcheck-failed` · `approved` (merged) · `published`.
Promotion notes for a post go in its `meta.yaml` as `promote: ...`.

Dates and days always in the author's time zone. Use day names from `schedule.yaml`; don't assume the week ends on Friday.

Report the next two weeks as a short list: date, day, title, status.
