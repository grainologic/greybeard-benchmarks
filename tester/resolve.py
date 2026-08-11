#!/usr/bin/env python3
"""Resolve a manual-review run with a hand verdict.

usage: python resolve.py <outdir> <arm> <rep> {pass|fail} "<verdict>"
       [--outcome CLASS] [--dest <resultset-dir>]

Appends a "MANUAL RESOLVED" line to the run's checks.txt and patches the
run's check_exit in results.csv from 2 to 0 (pass) or 1 (fail). With
--dest, also patches the persisted copy of results.csv and, when given
--outcome, the run's outcome column in the persisted metrics.csv (for
tests whose metrics hook classifies runs). Run this before persist.py in
the normal flow; --dest exists for fixing an already-persisted set.
"""

import argparse
import csv
import datetime
import os
import sys


def patch_csv(path, arm, rep, column, old, new):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    hits = [r for r in rows if r["arm"] == arm and r["rep"] == str(rep)]
    if len(hits) != 1:
        sys.exit(f"{path}: expected exactly one row for {arm}-r{rep}, found {len(hits)}")
    if old is not None and hits[0][column] != old:
        sys.exit(f"{path}: {arm}-r{rep} {column} is {hits[0][column]!r}, expected {old!r}; not patching")
    hits[0][column] = new
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("outdir")
    parser.add_argument("arm")
    parser.add_argument("rep", type=int)
    parser.add_argument("verdict", choices=["pass", "fail"])
    parser.add_argument("text")
    parser.add_argument("--outcome", default=None,
                        help="also set this run's outcome class in the persisted metrics.csv (needs --dest)")
    parser.add_argument("--dest", default=None,
                        help="already-persisted result set to patch as well")
    args = parser.parse_args()

    exit_code = "0" if args.verdict == "pass" else "1"
    today = datetime.date.today().isoformat()
    line = (f"MANUAL RESOLVED: {args.verdict.upper()} - {args.text.rstrip('.')}."
            f" Hand verdict {today}, check_exit patched 2->{exit_code}.")

    checks = os.path.join(args.outdir, f"{args.arm}-r{args.rep}", "checks.txt")
    with open(checks, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    patch_csv(os.path.join(args.outdir, "results.csv"),
              args.arm, args.rep, "check_exit", "2", exit_code)
    print(f"resolved {args.arm}-r{args.rep} {args.verdict.upper()}: checks.txt + results.csv")

    if args.dest:
        patch_csv(os.path.join(args.dest, "results.csv"),
                  args.arm, args.rep, "check_exit", "2", exit_code)
        print(f"patched persisted results.csv in {args.dest}")
        if args.outcome:
            patch_csv(os.path.join(args.dest, "metrics.csv"),
                      args.arm, args.rep, "outcome", None, args.outcome)
            print(f"patched persisted metrics.csv outcome -> {args.outcome}")
    elif args.outcome:
        sys.exit("--outcome needs --dest (metrics.csv only exists in a persisted set)")


if __name__ == "__main__":
    main()
