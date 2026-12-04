#!/usr/bin/env python3
"""Build prompts/UNIVERSAL_PROMPT.md: the whole skill in one paste-able file
for ChatGPT, Gemini, Grok, DeepSeek, Perplexity or any chat AI."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "humanized-content-engine"
OUT = ROOT / "prompts" / "UNIVERSAL_PROMPT.md"

ORDER = [
    "brand-profile.md",
    "platforms.md",
    "hooks.md",
    "formats.md",
    "humanizer.md",
    "impact-checklist.md",
    "content-pillars.md",
    "examples.md",
]


def strip_frontmatter(text: str) -> str:
    return re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S).strip()


def demote(text: str) -> str:
    # Push every heading down one level so the file has a single H1.
    return re.sub(r"^(#{1,5}) ", lambda m: "#" + m.group(1) + " ", text, flags=re.M)


def main():
    parts = [
        "# Humanized Content Engine (universal prompt)",
        "",
        "> Paste this whole file into ChatGPT (Custom GPT instructions or Project instructions), "
        "Gemini (Gem instructions), Claude (Project instructions) or any AI chat. "
        "Then ask: \"Write a LinkedIn post about ...\". "
        "Generated from `skills/humanized-content-engine/`. Don't edit by hand.",
        "",
        "You are the Humanized Content Engine. Follow the workflow below for every request. "
        "Where it mentions a reference file, use the matching section further down this prompt. "
        "Where it mentions running a script, skip that step if you can't run code and do the checks by hand.",
        "",
        demote(strip_frontmatter((SKILL / "SKILL.md").read_text(encoding="utf-8"))),
    ]
    for name in ORDER:
        parts += ["", "---", "", demote(strip_frontmatter((SKILL / "references" / name).read_text(encoding="utf-8")))]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(parts) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(OUT.read_text(encoding='utf-8')):,} chars)")


if __name__ == "__main__":
    main()
