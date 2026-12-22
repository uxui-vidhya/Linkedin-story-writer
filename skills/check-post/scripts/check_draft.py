#!/usr/bin/env python3
"""Check a LinkedIn draft for common machine-writing habits and LinkedIn limits.

Runs offline with the Python 3 standard library. Nothing is uploaded.

Usage:
    python3 check_draft.py draft.txt          # human-readable report
    python3 check_draft.py draft.txt --json   # JSON report
    python3 check_draft.py draft.txt --fix    # print a cleaned copy
    cat draft.txt | python3 check_draft.py -  # read from stdin

These are writing heuristics, not an AI detector.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

LINKEDIN_MAX_CHARS = 3000
HOOK_MAX_CHARS = 200
WORDS_LOW, WORDS_HIGH = 80, 350
MAX_EM_DASHES = 1
MAX_HASHTAGS = 3

INVISIBLE = {
    "\u200b": "zero-width space",
    "\u200c": "zero-width non-joiner",
    "\u200d": "zero-width joiner",
    "\u2060": "word joiner",
    "\ufeff": "byte-order mark",
    "\u00ad": "soft hyphen",
    "\u00a0": "non-breaking space",
    "\u202f": "narrow non-breaking space",
    "\u2009": "thin space",
}
TAG_CHARS = re.compile("[\U000e0000-\U000e007f]")

PATTERNS = {
    "empty contrast (It's not X, it's Y)": re.compile(
        r"\b(it'?s|this is|that'?s)\s+not\s+(just\s+)?[^.!?\n]{1,40}[,;]\s*(it'?s|this is|that'?s)\b",
        re.I,
    ),
    "reveal bridge (The result? ...)": re.compile(
        r"(^|[.!?]\s+|\n)(the (result|best part|secret|truth|kicker|catch|answer))\?", re.I
    ),
    "fake question (Want to know...?)": re.compile(
        r"\b(want to know|guess what|ready for this|sound familiar)\b[^.\n]*\?", re.I
    ),
    "performed sincerity": re.compile(
        r"\b(i'?ll be honest( with you)?|let me be (honest|real)|i'?m not gonna lie)\b", re.I
    ),
}

EMOJI = re.compile(
    "[\U0001f300-\U0001faff\U00002600-\U000027bf\U0001f000-\U0001f2ff\U0001f900-\U0001f9ff]"
)
PLACEHOLDER = re.compile(r"\[[^\]\n]{1,60}\]|\{\{[^}\n]{1,60}\}\}")
HASHTAG = re.compile(r"(?<!\w)#\w+")
SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+|\n+")


def load_phrases() -> list[str]:
    path = Path(__file__).with_name("stock_phrases.txt")
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip().lower()
        if line and not line.startswith("#"):
            out.append(line)
    return out


def find_phrases(text: str, phrases: list[str]) -> list[dict]:
    hits = []
    low = text.lower().replace("\u2019", "'")
    for phrase in phrases:
        pattern = r"(?<![\w-])" + re.escape(phrase) + r"(?:s|es|ed|ing)?(?![\w-])"
        count = len(re.findall(pattern, low))
        if count:
            hits.append({"phrase": phrase, "count": count})
    return hits


def sentences(text: str) -> list[str]:
    parts = [s.strip() for s in SENTENCE_SPLIT.split(text)]
    return [s for s in parts if len(s.split()) >= 2]


def hook(text: str) -> str:
    lines = [ln.strip() for ln in text.strip().splitlines() if ln.strip()]
    return " ".join(lines[:2])


def check(text: str) -> dict:
    phrases = load_phrases()
    words = re.findall(r"[A-Za-z0-9'\u2019-]+", text)
    sents = sentences(text)
    lengths = [len(s.split()) for s in sents]
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]

    invisible = {}
    for ch, name in INVISIBLE.items():
        n = text.count(ch)
        if n:
            invisible[name] = n
    tags = len(TAG_CHARS.findall(text))
    if tags:
        invisible["unicode tag characters"] = tags

    flags: list[str] = []
    notes: list[str] = []

    chars = len(text.strip())
    if chars > LINKEDIN_MAX_CHARS:
        flags.append(f"Too long for LinkedIn: {chars} characters (limit {LINKEDIN_MAX_CHARS}).")
    if len(words) < WORDS_LOW:
        notes.append(f"Short post: {len(words)} words. Fine if intended.")
    elif len(words) > WORDS_HIGH:
        notes.append(f"Long post: {len(words)} words. Most stories land in 120-250.")

    h = hook(text)
    if len(h) > HOOK_MAX_CHARS:
        flags.append(
            f"First two lines are {len(h)} characters; the hook may be cut before 'see more' "
            f"(aim for under {HOOK_MAX_CHARS})."
        )

    phrase_hits = find_phrases(text, phrases)
    if phrase_hits:
        listed = ", ".join(f"'{p['phrase']}'" + (f" x{p['count']}" if p["count"] > 1 else "") for p in phrase_hits)
        flags.append(f"Stock phrases: {listed}.")

    pattern_hits = {name: len(rx.findall(text)) for name, rx in PATTERNS.items()}
    pattern_hits = {k: v for k, v in pattern_hits.items() if v}
    for name, n in pattern_hits.items():
        flags.append(f"Sentence shape: {name}" + (f" x{n}" if n > 1 else "") + ".")

    em = text.count("\u2014")
    if em > MAX_EM_DASHES:
        flags.append(f"{em} em dashes; keep at most {MAX_EM_DASHES}.")

    if invisible:
        flags.append("Invisible characters: " + ", ".join(f"{k} x{v}" for k, v in invisible.items()) + ". Run with --fix.")

    placeholders = PLACEHOLDER.findall(text)
    if placeholders:
        notes.append("Placeholders to fill before posting: " + ", ".join(placeholders) + ".")

    hashtags = HASHTAG.findall(text)
    if len(hashtags) > MAX_HASHTAGS:
        flags.append(f"{len(hashtags)} hashtags; use {MAX_HASHTAGS} or fewer.")

    emoji = len(EMOJI.findall(text))
    if emoji > 3:
        flags.append(f"{emoji} emoji; most voices use none or one.")

    variation = None
    if len(lengths) >= 4:
        mean = statistics.mean(lengths)
        variation = round(statistics.pstdev(lengths) / mean, 2) if mean else 0
        if variation < 0.35:
            flags.append(
                f"Even rhythm: sentence lengths barely vary (variation {variation}). Mix long and short."
            )

    one_liners = sum(1 for p in paragraphs if len(p.strip().splitlines()) == 1 and len(p.split()) <= 6)
    if len(paragraphs) >= 5 and one_liners / len(paragraphs) > 0.6:
        flags.append("Fragment stairs: most paragraphs are a few words on one line. Join some into sentences.")

    return {
        "characters": chars,
        "words": len(words),
        "sentences": len(sents),
        "paragraphs": len(paragraphs),
        "hook_characters": len(h),
        "sentence_length_variation": variation,
        "stock_phrases": phrase_hits,
        "sentence_shapes": pattern_hits,
        "em_dashes": em,
        "invisible_characters": invisible,
        "placeholders": placeholders,
        "hashtags": len(hashtags),
        "emoji": emoji,
        "flags": flags,
        "notes": notes,
        "verdict": "ready to review" if not flags else f"{len(flags)} thing(s) to fix",
    }


def fix(text: str) -> str:
    for ch in INVISIBLE:
        text = text.replace(ch, " " if ch in "\u00a0\u202f\u2009" else "")
    text = TAG_CHARS.sub("", text)
    text = text.replace("\u2018", "'").replace("\u2019", "'")
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    text = text.replace("\u2026", "...")
    return text


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="draft text file, or - for stdin")
    ap.add_argument("--json", action="store_true", help="print the report as JSON")
    ap.add_argument("--fix", action="store_true", help="print a cleaned copy of the draft")
    args = ap.parse_args(argv)

    text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8")

    if args.fix:
        sys.stdout.write(fix(text))
        return 0

    report = check(text)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0

    print(f"Draft check: {report['verdict']}")
    print(
        f"  {report['words']} words, {report['characters']} characters, "
        f"{report['paragraphs']} paragraphs, hook {report['hook_characters']} characters"
    )
    for f in report["flags"]:
        print(f"  FIX   {f}")
    for n in report["notes"]:
        print(f"  NOTE  {n}")
    print("  (Writing heuristics, not an AI detector.)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
