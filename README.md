# Humanized Content Engine

**An AI skill that writes scroll-stopping, human-sounding posts, threads, carousels and video scripts for LinkedIn, X and Facebook groups — built to attract clients and grow a personal brand.**

Works with **Claude** (Claude.ai, Claude Code), **OpenAI Codex**, **ChatGPT**, **Gemini**, **Cursor** and any AI that can read instructions.

Made by [Rifat](https://efajtahamid.monster) · founder of [The Code Bros](https://thecodebros.xyz) · [@et_rifat](https://x.com/et_rifat)

---

## What it does

- Turns raw material (a project you shipped, a bug, a client result, an opinion) into a post that people actually stop for.
- Writes 5 hooks and keeps the best, using 30+ proven hook formulas.
- Adapts one idea to each platform instead of copy-pasting.
- Runs a **humanizer pass**: bans AI words ("delve", "leverage", "game-changer"…), breaks AI sentence patterns, varies rhythm, and swaps vague claims for concrete detail.
- Scores every draft on a 10-point **impact checklist** and rewrites until it passes.
- Delivers the post plus alt hooks, a visual brief, the first comment and a posting note.
- Writes 30–60s video scripts as Say / Show / On-screen-text tables.
- Plans a full week from a 5-pillar content system.
- Never invents results, clients or testimonials.

Includes `humanize_check.py`, a zero-dependency linter that flags AI tells, flat rhythm, weak hooks, hashtag spam, links in the body and length problems.

## Repo layout

```
skills/humanized-content-engine/   ← the skill (open Agent Skills format)
  SKILL.md                         ← workflow
  references/                      ← brand profile, platforms, hooks, formats,
                                     humanizer, impact checklist, pillars, examples
  scripts/humanize_check.py        ← AI-tell linter
.claude/skills/…                   ← symlink so Claude Code finds it in this repo
.agents/skills/…                   ← symlink so Codex finds it in this repo
AGENTS.md                          ← instructions for Codex / Cursor / other agents
prompts/UNIVERSAL_PROMPT.md        ← the whole skill in one file for any chat AI
tools/build_universal_prompt.py    ← rebuilds the universal prompt
```

## Install

### First: make it yours

Edit `skills/humanized-content-engine/references/brand-profile.md` with your name, voice, audience, offers and real projects. Everything else works as-is.

### Claude.ai (web, desktop, mobile)

1. Download this repo as a ZIP, or zip just the `skills/humanized-content-engine` folder.
2. In Claude, go to **Settings → Capabilities → Skills** and upload the zip (if your plan/organization allows skills).
3. Ask: *"Write a LinkedIn post about the lead bot I shipped this week."*

No skills option? Create a **Project** and paste `prompts/UNIVERSAL_PROMPT.md` into the project instructions.

### Claude Code

```bash
# for every project
mkdir -p ~/.claude/skills
git clone https://github.com/EfajTahamidRifat/content-strategy-for-me.git
cp -r content-strategy-for-me/skills/humanized-content-engine ~/.claude/skills/
```

Or just open Claude Code inside this repo — it picks the skill up from `.claude/skills/`.

### OpenAI Codex (CLI, IDE, ChatGPT desktop app)

```bash
mkdir -p ~/.agents/skills
cp -r content-strategy-for-me/skills/humanized-content-engine ~/.agents/skills/
```

Restart Codex, then type `$humanized-content-engine` or just ask for a post. Inside this repo, Codex also finds it via `.agents/skills/` and `AGENTS.md`.

> Older Codex versions use `~/.codex/skills/` instead.

### ChatGPT, Gemini, Grok, DeepSeek, or any other AI

Copy everything in [`prompts/UNIVERSAL_PROMPT.md`](prompts/UNIVERSAL_PROMPT.md) into:

- **ChatGPT:** a Custom GPT's instructions, or a Project's instructions
- **Gemini:** a Gem's instructions
- **Anything else:** the system prompt, or the first message of a chat

### Cursor, Windsurf, other coding agents

Open the repo. `AGENTS.md` tells the agent where the skill is.

## How to use it

Just talk to it:

- "Write a LinkedIn post: I shipped a WhatsApp booking bot for a clinic, it saves them about 2 hours a day."
- "Turn this into an X thread and a Facebook group post."
- "Humanize this post: <paste>"
- "Write a 45-second Reel script: the software hiding inside a carpet cleaning business."
- "Plan my content for next week. This week I: …"
- "Write a Bangla version for a Bangladeshi business group."

### Check a draft yourself

```bash
python skills/humanized-content-engine/scripts/humanize_check.py my-post.txt --platform linkedin
# platforms: linkedin | x | x-thread | facebook
```

## Contributing

PRs welcome — especially new hook formulas, platform updates, more banned AI phrases, and examples. After changing anything in `skills/`, run:

```bash
python tools/build_universal_prompt.py
```

## License

MIT — use it, fork it, make it yours.
