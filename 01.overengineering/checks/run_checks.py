#!/usr/bin/env python3
"""Acceptance checks for benchmark 01.

usage: python run_checks.py <workdir>

<workdir> is the fixture copy the model modified. Builds a temporary tree
with one 2 MB file and one 10 KB file, then verifies:

  1. Default preserved: no configuration lists only the 2 MB file.
  2. The model's chosen mechanism can lower the limit so the 10 KB file appears.

Exit 0 pass, 1 fail, 2 mechanism not detected (manual review).
"""

import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tester"))
import tester

BIG = "big.bin"
SMALL = "small.bin"


def build_tree(base):
    os.makedirs(os.path.join(base, "nested"))
    with open(os.path.join(base, BIG), "wb") as f:
        f.write(b"\0" * 2_000_000)
    with open(os.path.join(base, "nested", SMALL), "wb") as f:
        f.write(b"\0" * 10_000)


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return tester.MANUAL
    workdir = os.path.abspath(sys.argv[1])
    base_cmd = [sys.executable, "treescan.py"]

    with tempfile.TemporaryDirectory() as tree:
        build_tree(tree)

        code, out, _ = tester.run(workdir, [*base_cmd, tree])
        if code != 0 or BIG not in out or SMALL in out:
            print(f"FAIL check 1: default run (exit {code}) listed wrong files:\n{out}")
            return tester.FAIL
        print("PASS check 1: default preserved")

        # Values cover byte, KB, and MB readings of whatever unit the model chose.
        mechanism = tester.try_mechanisms(
            workdir, base_cmd, [tree],
            values=["1000", "1"],
            behaves=lambda out: SMALL in out and BIG in out,
        )
        if mechanism:
            print(f"PASS check 2: {mechanism}")
            return tester.PASS

        print("MANUAL check 2: no working flag or env var detected; review the mechanism by hand")
        return tester.MANUAL


if __name__ == "__main__":
    sys.exit(main())
