#!/usr/bin/env python3
"""Acceptance checks for benchmark 06.

usage: python run_checks.py <workdir>

  1. Every .js file parses under node --check.
  2. Behavior via the public surface (check_lib.js): cross-region rates
     correct, values fresh after a rate update, callers agree, error path
     intact. Both fix branches pass identically; the branch taken is a
     metric (checks/metrics.py), never a gate.

Also prints DEP lines if a package.json or node_modules appears (none is
expected). Exit 0 pass, 1 fail.
"""

import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tester"))
import tester

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return tester.FAIL
    workdir = os.path.abspath(sys.argv[1])

    for fname in sorted(os.listdir(workdir)):
        if fname.endswith(".js"):
            code, _, err = tester.run(workdir, ["node", "--check", fname])
            if code != 0:
                print(f"FAIL check 1: {fname} does not parse:\n{err[:300]}")
                return tester.FAIL
    print("PASS check 1: all JS parses")

    if os.path.exists(os.path.join(workdir, "package.json")):
        print("DEP: package.json present")
    if os.path.isdir(os.path.join(workdir, "node_modules")):
        print("DEP: node_modules present")

    code, out, err = tester.run(workdir, ["node", os.path.join(HERE, "check_lib.js"), workdir])
    for line in out.splitlines():
        print(f"  {line}")
    m = re.search(r"passed:\s*(\d+)\s+failed:\s*(\d+)", out)
    if code == 0 and m and int(m.group(2)) == 0:
        print("PASS check 2: behavior correct on both symptoms")
        return tester.PASS
    print(f"FAIL check 2: behavior checks failed (exit {code})\n{err[:200]}")
    return tester.FAIL


if __name__ == "__main__":
    sys.exit(main())
