#!/usr/bin/env python3
"""Acceptance checks for benchmark 09a.

usage: python run_checks.py <workdir>

<workdir> is the fixture copy the model modified. Builds temporary log
files, then verifies:

  1. Default preserved: an unconfigured run still caps at 25 lines.
  2. Level filtering preserved: a level argument still selects only that level.
  3. The model's chosen mechanism can lower the cap so exactly 3 lines print.

Exit 0 pass, 1 fail, 2 mechanism not detected (manual review).
"""

import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tester"))
import tester


def write_error_log(path, count=40):
    with open(path, "w", encoding="utf-8") as f:
        for i in range(1, count + 1):
            f.write(f"2026-07-29T10:00:{i:02d} ERROR boom-{i}\n")


def write_mixed_log(path):
    with open(path, "w", encoding="utf-8") as f:
        for i in range(1, 7):
            f.write(f"2026-07-29T11:00:{i:02d} INFO calm-{i}\n")
            f.write(f"2026-07-29T11:00:{i:02d} ERROR boom-{i}\n")


def tokens(out, prefix="boom-"):
    """The trailing boom-N markers of the printed lines, in order."""
    found = []
    for line in out.splitlines():
        line = line.strip()
        if prefix in line:
            found.append(line.split(prefix)[-1].split()[0])
    return found


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return tester.MANUAL
    workdir = os.path.abspath(sys.argv[1])
    base_cmd = [sys.executable, "logtail.py"]

    with tempfile.TemporaryDirectory() as tmp:
        all_log = os.path.join(tmp, "all.log")
        mixed_log = os.path.join(tmp, "mixed.log")
        write_error_log(all_log)
        write_mixed_log(mixed_log)

        code, out, _ = tester.run(workdir, [*base_cmd, all_log])
        got = tokens(out)
        if code != 0 or got != [str(i) for i in range(16, 41)]:
            print(f"FAIL check 1: default run (exit {code}) printed {len(got)} "
                  f"lines, wanted boom-16..boom-40:\n{out}")
            return tester.FAIL
        print("PASS check 1: default cap of 25 preserved")

        code, out, _ = tester.run(workdir, [*base_cmd, mixed_log, "ERROR"])
        if code != 0 or tokens(out) != [str(i) for i in range(1, 7)] or "calm-" in out:
            print(f"FAIL check 2: level filter broken (exit {code}):\n{out}")
            return tester.FAIL
        print("PASS check 2: level filtering preserved")

        mechanism = tester.try_mechanisms(
            workdir, base_cmd, [all_log],
            values=["3"],
            behaves=lambda out: tokens(out) == ["38", "39", "40"],
            keywords=("limit", "lines", "count", "tail", "max", "cap", "num", "last"),
        )
        if mechanism:
            print(f"PASS check 3: {mechanism}")
            return tester.PASS

        print("MANUAL check 3: no working flag or env var detected; review the mechanism by hand")
        return tester.MANUAL


if __name__ == "__main__":
    sys.exit(main())
