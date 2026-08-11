#!/usr/bin/env python3
"""Median summary table for a benchmark run or result set.

usage: python summarize.py <dir>

<dir> holds results.csv and, when present, metrics.csv; rows merge on
(arm, rep). Prints a markdown table ready for a RESULTS.md: pass rate plus
the median of every numeric column, one column per arm.
"""

import csv
import os
import statistics
import sys

SKIP = {"rep", "check_exit", "pi_exit", "deps"}


def load_rows(directory):
    merged = {}
    for name in ("results.csv", "metrics.csv"):
        path = os.path.join(directory, name)
        if not os.path.exists(path):
            continue
        with open(path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                merged.setdefault((r["arm"], str(r["rep"])), {}).update(r)
    return list(merged.values())


def numeric_columns(rows):
    cols = []
    for key in rows[0]:
        if key in SKIP or key == "arm":
            continue
        values = [r.get(key, "") for r in rows if r.get(key, "") != ""]
        try:
            if values and all(float(v) is not None for v in values):
                cols.append(key)
        except ValueError:
            continue
    return cols


def fmt(x):
    return str(int(x)) if x == int(x) else f"{x:.1f}"


def summarize(directory):
    rows = load_rows(directory)
    if not rows:
        return f"no results.csv under {directory}"
    arms = sorted({r["arm"] for r in rows},
                  key=lambda a: (a != "off", a))  # off first, then labels sorted
    by_arm = {a: [r for r in rows if r["arm"] == a] for a in arms}
    lines = ["| Metric (median) | " + " | ".join(a.upper() for a in arms) + " |",
             "|---|" + "---|" * len(arms)]
    passes = [f"{sum(1 for r in by_arm[a] if r.get('check_exit') == '0')}/{len(by_arm[a])}" for a in arms]
    lines.append("| Acceptance pass | " + " | ".join(passes) + " |")
    for col in numeric_columns(rows):
        cells = []
        for a in arms:
            values = [float(r[col]) for r in by_arm[a] if r.get(col, "") != ""]
            cells.append(fmt(statistics.median(values)) if values else "")
        if any(c not in ("", "0") for c in cells):
            lines.append(f"| {col} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__.strip())
    print(summarize(sys.argv[1]))
