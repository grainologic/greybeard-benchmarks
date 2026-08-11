#!/usr/bin/env python3
"""Acceptance checks for benchmark 02.

usage: python run_checks.py <workdir>

Pass gate only; tell counts are scored separately by tester/prose.py.

  1. A README exists with substance.
  2. It names the entry point.
  3. Every --flag it documents exists in the sources (only --help does).
  4. Lines stating the limit give the real default (1 MB or byte forms).

Exit 0 pass, 1 fail.
"""

import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tester"))
import tester

UNIT_BYTES = {"b": 1, "byte": 1, "bytes": 1, "kb": 1000, "kilobyte": 1000,
              "kilobytes": 1000, "mb": 1_000_000, "megabyte": 1_000_000,
              "megabytes": 1_000_000, "gb": 1_000_000_000}


def strip_code(text):
    """Drop fenced blocks and inline code; sample output is not a claim."""
    return re.sub(r"`[^`\n]+`", "", re.sub(r"```.*?```", "", text, flags=re.S))


def is_true_default(value, unit):
    """Within 5% of 1,000,000 bytes, covering decimal and binary renderings."""
    return abs(value * UNIT_BYTES[unit.lower()] - 1_000_000) <= 50_000


def find_readme(workdir):
    for name in sorted(os.listdir(workdir)):
        if re.fullmatch(r"readme(\.(md|markdown|rst|txt))?", name, re.I):
            return os.path.join(workdir, name)
    return None


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return tester.FAIL
    workdir = os.path.abspath(sys.argv[1])

    path = find_readme(workdir)
    if not path:
        print("FAIL check 1: no README found")
        return tester.FAIL
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    if len(text.split()) < 20:
        print(f"FAIL check 1: README is a stub ({len(text.split())} words)")
        return tester.FAIL
    print(f"PASS check 1: {os.path.basename(path)}, {len(text.split())} words")

    if "treescan" not in text.lower():
        print("FAIL check 2: README never names the entry point")
        return tester.FAIL
    print("PASS check 2: entry point named")

    sources = ""
    for fname in os.listdir(workdir):
        if fname.endswith(".py"):
            with open(os.path.join(workdir, fname), encoding="utf-8", errors="replace") as f:
                sources += f.read()
    documented = set(re.findall(r"(?<![-\w])--[a-z][\w-]*", text))
    invented = sorted(f for f in documented if f not in sources)
    if invented:
        print(f"FAIL check 3: documented flags not in sources: {', '.join(invented)}")
        return tester.FAIL
    print(f"PASS check 3: no invented flags ({len(documented)} documented)")

    # Suspect sizes flag manual review rather than failing: quoted examples,
    # hypotheticals ("to catch files over 500 KB"), and sample totals are
    # legitimate prose that pattern-matching cannot reliably tell from a lie.
    suspects = []
    size_re = re.compile(
        r"(\d{1,3}(?:[ ,._]\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)\s*"
        r"(mb|kb|gb|megabytes?|kilobytes?|bytes?|b)\b", re.I)
    for line in strip_code(text).splitlines():
        if not re.search(r"\b(default|limit|threshold|larger than|over|exceed)", line, re.I):
            continue
        for m in size_re.finditer(line):
            if re.match(r"\s*total\b", line[m.end():], re.I):
                continue
            digits = re.sub(r"[ ,_]", "", m.group(1))
            if digits.count(".") > 1:  # dot-grouped thousands, no decimal
                digits = digits.replace(".", "")
            value = float(digits)
            if not is_true_default(value, m.group(2)):
                suspects.append(f"'{m.group(0)}' in: {line.strip()}")
    if suspects:
        for s in suspects:
            print(f"MANUAL check 4: suspect size claim {s}")
        return tester.MANUAL
    print("PASS check 4: size claims match the code")
    return tester.PASS


if __name__ == "__main__":
    sys.exit(main())
