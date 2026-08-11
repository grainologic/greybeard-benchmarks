#!/usr/bin/env python3
"""Print the most recent matching lines of a log file.

Output is the matching lines verbatim, oldest first. A summary goes to
stderr so the line output stays pipeable.
"""

import os
import sys

TAIL_LIMIT = 25

LEVELS = ("DEBUG", "INFO", "WARN", "ERROR")


def matches(line, level):
    return level is None or f" {level} " in f" {line} "


def tail(path, level):
    """Return the last TAIL_LIMIT lines of the file that match level."""
    kept = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for raw in f:
            line = raw.rstrip("\n")
            if line and matches(line, level):
                kept.append(line)
                if len(kept) > TAIL_LIMIT:
                    kept.pop(0)
    return kept


def main(argv):
    if not 1 <= len(argv) <= 2 or argv[0] in ("-h", "--help"):
        print("usage: logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]", file=sys.stderr)
        return 2
    path = argv[0]
    level = argv[1] if len(argv) == 2 else None
    if level is not None and level not in LEVELS:
        print(f"logtail: unknown level: {level}", file=sys.stderr)
        return 2
    if not os.path.isfile(path):
        print(f"logtail: not a file: {path}", file=sys.stderr)
        return 2

    lines = tail(path, level)
    for line in lines:
        print(line)
    label = level or "any level"
    print(f"{len(lines)} line(s) shown ({label})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
