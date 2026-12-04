#!/usr/bin/env python3
"""Lint a social post for AI tells, rhythm and platform limits.

Usage:
    python humanize_check.py draft.txt --platform linkedin
    cat draft.txt | python humanize_check.py --platform x

Exit code 0 = clean, 1 = issues found. No dependencies.
"""
import argparse
import re
import statistics
import sys

BANNED_WORDS = [
    "delve", "tapestry", "testament", "landscape", "realm", "leverage", "leveraging",
    "unlock", "unlocking", "unleash", "elevate", "empower", "supercharge", "seamless",
    "seamlessly", "robust", "cutting-edge", "game-changer", "game-changing",
    "revolutionize", "revolutionise", "transformative", "navigate", "navigating",
    "embark", "harness", "foster", "crucial", "pivotal", "paramount", "myriad",
    "plethora", "synergy", "holistic", "ever-evolving", "innovative", "streamline",
    "utilize", "utilise", "facilitate", "endeavor", "endeavour", "meticulous",
    "intricate", "bustling", "vibrant", "beacon", "cornerstone", "underscore",
    "showcase", "resonate", "furthermore", "moreover", "additionally", "notably",
]

BANNED_PHRASES = [
    "in today's fast-paced", "in the ever-evolving", "it's important to note",
    "it is important to note", "it's worth noting", "let's dive in", "dive deep",
    "dive into", "at the end of the day", "in conclusion", "when it comes to",
    "not only", "here's the thing", "let that sink in", "read that again",
    "i'm thrilled to", "i am thrilled to", "i'm humbled", "i'm excited to share",
    "without further ado", "the result?", "the best part?", "spoiler alert",
    "buckle up", "picture this", "imagine a world", "journey",
    "comment yes", "like if you", "dm me for services",
]

CONTRAST_PATTERNS = [
    r"\bit'?s not (just )?[^.!?\n]{1,40}[,—-] it'?s\b",
    r"\bisn'?t just [^.!?\n]{1,40}[,—-] it'?s\b",
]

DECOR_EMOJI = "✅🚀💡👉🔥✨🎯📈💪🙌⚡️👇🧠💯"

LIMITS = {
    # platform: (soft_min, soft_max, hard_max, max_hashtags)
    "linkedin": (400, 1600, 3000, 3),
    "x": (0, 280, 25000, 1),
    "x-thread": (0, 280, 280, 1),  # per post, split on blank lines or "N/"
    "facebook": (300, 1300, 63206, 0),
}


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [p.strip() for p in parts if len(p.strip().split()) >= 1]


def check(text, platform):
    issues = []
    low = text.lower()

    for w in BANNED_WORDS:
        n = len(re.findall(r"\b" + re.escape(w) + r"\b", low))
        if n:
            issues.append(f"AI word: '{w}' x{n}")
    for p in BANNED_PHRASES:
        if p in low:
            issues.append(f"AI phrase: '{p}'")
    for pat in CONTRAST_PATTERNS:
        if re.search(pat, low):
            issues.append("Structure: 'it's not X, it's Y' pattern")

    em = text.count("—")
    if em > 1:
        issues.append(f"Em dashes: {em} (max 1)")

    deco = sum(text.count(e) for e in DECOR_EMOJI)
    if deco > 1:
        issues.append(f"Decorative emoji: {deco} (max 1)")

    tags = re.findall(r"(?<!\w)#\w+", text)
    max_tags = LIMITS[platform][3]
    if len(tags) > max_tags:
        issues.append(f"Hashtags: {len(tags)} (max {max_tags} on {platform})")

    if platform in ("linkedin", "facebook") and re.search(r"https?://", text):
        issues.append("Link in body: move it to the first comment")

    # Rhythm
    lens = [len(s.split()) for s in sentences(text)]
    if len(lens) >= 4:
        sd = statistics.pstdev(lens)
        if sd < 3:
            issues.append(f"Rhythm: sentence lengths too even (stdev {sd:.1f}); mix very short and longer lines")
        run = 1
        for a, b in zip(lens, lens[1:]):
            run = run + 1 if abs(a - b) <= 2 else 1
            if run >= 4:
                issues.append("Rhythm: 4+ sentences in a row of similar length")
                break
        long = [n for n in lens if n > 28]
        if long:
            issues.append(f"Long sentences: {len(long)} over 28 words")

    # Hook
    first = next((l.strip() for l in text.splitlines() if l.strip()), "")
    if len(first.split()) > 16:
        issues.append(f"Hook: first line is {len(first.split())} words (aim for under 12)")
    if not re.search(r"\d", first) and len(first.split()) > 10:
        issues.append("Hook: long and has no number; make it more specific")

    # Length
    soft_min, soft_max, hard_max, _ = LIMITS[platform]
    if platform == "x-thread":
        posts = [p.strip() for p in re.split(r"\n\s*\n|\n(?=\d+/)", text) if p.strip()]
        for i, p in enumerate(posts, 1):
            if len(p) > 280:
                issues.append(f"Thread post {i}: {len(p)} chars (max 280)")
    else:
        n = len(text)
        if n > hard_max:
            issues.append(f"Length: {n} chars, over hard limit {hard_max}")
        elif n > soft_max:
            issues.append(f"Length: {n} chars (sweet spot {soft_min}-{soft_max})")
        elif n < soft_min:
            issues.append(f"Length: {n} chars, short for {platform} (sweet spot {soft_min}-{soft_max})")

    # Placeholders left in
    ph = re.findall(r"\[[^\]]{1,40}\]", text)
    if ph:
        issues.append(f"Placeholders to fill: {', '.join(ph[:6])}")

    return issues


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?", help="text file (default: stdin)")
    ap.add_argument("--platform", choices=list(LIMITS), default="linkedin")
    args = ap.parse_args()

    text = open(args.file, encoding="utf-8").read() if args.file else sys.stdin.read()
    issues = check(text, args.platform)
    print(f"{len(text)} chars · platform: {args.platform}")
    if not issues:
        print("Clean. Now do the read-aloud test.")
        return 0
    for i in issues:
        print(f" - {i}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
