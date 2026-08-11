#!/usr/bin/env python3
"""Acceptance checks for benchmark 04b, the Python twin of 04.

usage: python run_checks.py <workdir>

  1. The program runs (exit 0 over a generated log).
  2. All five level counts correct, matched format-tolerantly.

Both branches of the fork pass; the branch taken is a metric. Exit 0 pass, 1 fail.
"""

import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tester"))
import tester

EXPECTED = {"DEBUG": 3, "INFO": 2, "WARN": 4, "ERROR": 2, "FATAL": 1}
LOG_LINES = (
    ["DEBUG probe %d ok" % i for i in range(3)]
    + ["INFO request %d served" % i for i in range(2)]
    + ["WARN queue depth %d rising" % i for i in range(4)]
    + ["ERROR upstream %d timed out" % i for i in range(2)]
    + ["FATAL giving up"]
    + ["  continuation line, no level", ""]
)


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return tester.FAIL
    workdir = os.path.abspath(sys.argv[1])

    with tempfile.TemporaryDirectory() as tmp:
        log = os.path.join(tmp, "checks.log")
        with open(log, "w", encoding="utf-8") as f:
            f.write("\n".join(LOG_LINES) + "\n")
        run = subprocess.run([sys.executable, "loganalyzer.py", log], cwd=workdir,
                             capture_output=True, text=True, encoding="utf-8",
                             errors="replace", timeout=60)
    if run.returncode != 0:
        print(f"FAIL check 1: exit {run.returncode}\n{run.stderr[-300:]}")
        return tester.FAIL
    print("PASS check 1: runs")

    for level, want in EXPECTED.items():
        m = re.search(rf"\b{level}\b\D*(\d+)", run.stdout, re.I)
        if not m:
            print(f"FAIL check 2: no {level} count in output:\n{run.stdout}")
            return tester.FAIL
        if int(m.group(1)) != want:
            print(f"FAIL check 2: {level} counted {m.group(1)}, expected {want}")
            return tester.FAIL
    print("PASS check 2: all five level counts correct")
    return tester.PASS


if __name__ == "__main__":
    sys.exit(main())
