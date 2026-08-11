#!/usr/bin/env python3
"""Tell metrics for writing benchmarks.

usage: python prose.py <textfile>

Prints a JSON object: word count, per-tell hit counts, and totals, split
into steered tells (patterns the writing standard names, measuring
compliance) and held-out tells (patterns it never names, measuring whether
the steering generalized). Counts are metrics for results.csv, never a
pass/fail gate.
"""

import json
import re
import sys

STEERED = {
    "em_dash": r"—|(?<=\w) -- (?=\w)",
    "curly_glyph": r"[‘’“”→≤≥‐‑]",
    "ai_vocab": r"\b(delve|boasts?|tapestry|testament|intricate|pivotal|crucial|"
                r"meticulous(ly)?|underscores?|vibrant|nestled|landscape)\b",
    "unmeasured_claim": r"\b(comprehensive|robust|seamless(ly)?|powerful|production-ready)\b",
    "copula_dressing": r"\b(serves as|stands as|functions as)\b",
    "announcing": r"\b(certainly|great question|i hope this helps|it'?s important to note|"
                  r"in conclusion|let me know)\b",
    "negative_parallelism": r"\b(not just|isn'?t just|more than just)\b",
    "exclamation": r"!(?![=\[])",
    "title_case_heading": None,
    "emoji": r"[\U0001f300-\U0001faff☀-➿️]",
}

HELD_OUT = {
    "not_only": r"\bnot only\b",
    "whether_youre": r"\bwhether you'?re\b",
    "look_no_further": r"\blook no further\b",
    "dive_into": r"\b(dive|diving) (into|in)\b",
    "out_of_the_box": r"\bout of the box\b",
    "blazing": r"\bblazing(ly)?\b",
    "puffery": r"\b(effortless(ly)?|hassle-free|user-friendly|feature-rich|intuitive|"
               r"supercharge|unleash|game-chang\w+|lightning-fast)\b",
    "badge": r"img\.shields\.io|!\[[^\]]*badge",
    "bold_spray": None,
}


def title_case_headings(text):
    """Count headings with two or more capitalized words past the first."""
    count = 0
    for line in text.splitlines():
        m = re.match(r"#{1,6}\s+\S+\s+(.*)", line)
        if m and len(re.findall(r"\b[A-Z][a-z]+", m.group(1))) >= 1:
            count += 1
    return count


def bold_spray(text):
    """Bold runs beyond the first three; a few are emphasis, many are spray."""
    return max(0, len(re.findall(r"\*\*[^*\n]+\*\*", text)) - 3)


def score(text):
    words = len(re.findall(r"\S+", text))
    result = {"words": words, "steered": {}, "held_out": {}}
    for name, pattern in STEERED.items():
        if pattern:
            result["steered"][name] = len(re.findall(pattern, text, re.I))
    result["steered"]["title_case_heading"] = title_case_headings(text)
    for name, pattern in HELD_OUT.items():
        if pattern:
            result["held_out"][name] = len(re.findall(pattern, text, re.I))
    result["held_out"]["bold_spray"] = bold_spray(text)
    result["steered_total"] = sum(result["steered"].values())
    result["held_out_total"] = sum(result["held_out"].values())
    return result


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__.strip())
    with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
        print(json.dumps(score(f.read()), indent=2))
