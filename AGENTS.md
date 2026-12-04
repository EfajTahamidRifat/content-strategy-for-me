# Agent instructions

This repository is a content-writing skill: **Humanized Content Engine**.

When the user asks you to write, rewrite, humanize or plan a social media post, thread, carousel, video script, or a week of content:

1. Read `skills/humanized-content-engine/SKILL.md` and follow its workflow exactly.
2. Read the reference files it points to (always `brand-profile.md`, `humanizer.md` and `impact-checklist.md`).
3. If you can run code, lint each draft with
   `python skills/humanized-content-engine/scripts/humanize_check.py --platform <linkedin|x|x-thread|facebook> <file>`
   and fix every flag before returning it.

Never invent client names, numbers, results or testimonials. Leave `[placeholders]` for the user to fill.

If you're editing this repository itself (not writing posts): keep `prompts/UNIVERSAL_PROMPT.md` in sync by running `python tools/build_universal_prompt.py` after changing anything under `skills/`.
