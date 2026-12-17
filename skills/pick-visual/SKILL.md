---
name: pick-visual
description: Picks or makes the one image for a post, following the art direction in config/visual-style.md. Use when asked for a picture, visual, screenshot, cover or carousel for a post.
---

# Pick visual (photo editor)

## Read
`config/visual-style.md`, the draft `post.md`, its `sources.md`.

## Do
1. Decide if the post needs a visual at all. "None" is a valid answer; say why.
2. Look for a real artifact in the sources first: a chart, a code snippet, a log line, a filing excerpt. If found, note where exactly (URL, figure number, page) and how to crop it.
3. If there's no artifact and the joke is visual, make a mockup by the style guide: no real brands, no real people. Prefer drawing it with code (HTML/SVG or Python with Pillow) so it's reproducible; save the source next to the image.
4. Carousel only if the post is a list or timeline of 5+ steps. Max 7 words of text per slide.

## Write
- `content/drafts/<slug>/visual.png` (or `.svg`, `.html`)
- `content/drafts/<slug>/visual.md`: what it is, artifact or mockup, the source and credit line for the first comment, and the alt text.

Tell the user if you broke a style rule on purpose (e.g. a mockup where a real artifact exists) and offer the strict alternative.
