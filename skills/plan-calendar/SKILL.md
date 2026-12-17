---
name: plan-calendar
description: Plans when and where posts go out and keeps content/calendar.csv up to date. Use when asked to schedule a post, plan the week, see what's coming, or decide where to promote a post.
---

# Plan calendar (managing editor and social media)

## Read
`config/schedule.yaml`, `config/channels.yaml`, `config/promotion.md`, `content/calendar.csv`, the list of drafts in `content/drafts/` and their `factcheck.md` verdicts.

## Do
1. Fill the next open slots from `schedule.yaml` (days, time, time zone). Only drafts whose fact-check says **ready** or **ready after fixes** (fixed) go in a slot.
2. Light, ironic posts go on the end-of-week slot (`end_of_week` in `schedule.yaml`). Heavier ones early in the week.
3. Never put two posts on the same idea in one week.
4. For each slot, write where to promote: first comment, hashtags (checked as currently active), cross-posts from `promotion.md`.
5. When the user says a post is published: set its status to `published`, add the URL, and move `content/drafts/<slug>/` to `content/published/<date>-<slug>/`.

## Calendar format
`content/calendar.csv`, one row per post:
```
date,time,timezone,channel,slug,title,status,hashtags,promote,url
```
`status`: idea · draft · checked · scheduled · published.

Dates and days always in the author's time zone. Use day names from `schedule.yaml`; don't assume the week ends on Friday.

Report the next two weeks as a short list: date, day, title, status.
