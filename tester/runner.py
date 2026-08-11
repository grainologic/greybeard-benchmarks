#!/usr/bin/env python3
"""A/B runner for coding benchmarks.

usage: python runner.py <testdir> --out <dir> [--arms off,on] [--reps 5]
       [--rep N] [--model claude-sonnet-5] [--thinking medium]
       [--greybeard <path-or-git>] [--axes code,prose]

An arm label is either "off" (bare pi), "on" (greybeard with the --axes
value, default code; the classic two-arm form), or a plus-separated axes
spec such as "code", "prose", or "code+prose": greybeard with exactly those
axes. Spec labels make the arm column self-describing in multi-arm designs
(test 09). Axes are passed with greybeard's own --greybeard pi flag, so the
runner needs greybeard 1.1 or later; a bad or unsupported spec fails the
run loudly instead of steering with the wrong axes.

For each arm and rep: copy <testdir>/fixture to a fresh workdir, git init and
commit, run pi headless with the arm's flags and <testdir>/prompt.txt as the
prompt, capture the diff and the JSON event stream, run the test's acceptance
checks, and write a row to results.csv in the output directory. Rows carry
run metadata (test, model, axes, greybeard version and git state, pi version,
timestamp), so the CSV is self-describing once it leaves the output directory.

--rep N reruns exactly rep N of the given arms into the same output
directory, replacing that row and run directory: the redo path for an API
casualty or a crash, without touching the other reps.
"""

import argparse
import csv
import json
import os
import shutil
import stat
import subprocess
import sys
import time

BASE_FLAGS = [
    "--no-extensions", "--no-skills", "--no-prompt-templates",
    "--no-context-files", "--no-approve", "--no-session",
]

VALID_AXES = ("code", "prose", "test")

FIELDS = [
    "arm", "rep", "check_exit", "files_changed", "added", "removed", "net",
    "tokens_in", "tokens_out", "cache_read", "cache_write", "duration_s", "pi_exit",
    "test", "model", "thinking", "axes", "greybeard_version", "greybeard_commit",
    "greybeard_dirty", "pi_version", "timestamp",
]


def greybeard_meta(source):
    """Version and git state of the extension under test.

    A local path resolves to its package.json version plus commit and dirty
    state (tracked changes only; untracked files do not make a run dirty).
    A git or npm source is opaque: the source string itself is the pin.
    """
    if not source:
        return "", "", ""
    path = os.path.abspath(source)
    if not os.path.exists(path):
        return "", source, ""
    root = os.path.dirname(path)
    version = ""
    try:
        with open(os.path.join(root, "package.json"), encoding="utf-8") as f:
            version = json.load(f).get("version", "")
    except (OSError, ValueError):
        pass
    commit = git(root, "rev-parse", "--short", "HEAD").stdout.strip()
    status = git(root, "status", "--porcelain").stdout.splitlines()
    dirty = "yes" if any(not l.startswith("??") for l in status) else "no"
    return version, commit, dirty


def git(workdir, *args):
    # utf-8 explicitly: text=True alone decodes with the Windows locale codepage
    # and crashes the reader thread on any non-cp1252 byte in a diff.
    return subprocess.run(
        ["git", "-C", workdir, *args], capture_output=True, text=True, check=False,
        encoding="utf-8", errors="replace",
    )


def token_totals(events_path):
    """Sum usage across message_end events in the pi JSON event stream."""
    totals = {"input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0}
    with open(events_path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if event.get("type") != "message_end":
                continue
            usage = event.get("message", {}).get("usage") or {}
            for key in totals:
                value = usage.get(key)
                if isinstance(value, (int, float)):
                    totals[key] += value
    return totals


def run_one(pi, testdir, outroot, arm, arm_flags, rep, model, thinking, prompt,
            timeout):
    rundir = os.path.join(outroot, f"{arm}-r{rep}")
    workdir = os.path.join(rundir, "workdir")
    # A redo replaces the run wholesale. Git object files are read-only on
    # Windows, so a plain rmtree fails on them; chmod and retry.
    if os.path.exists(rundir):
        shutil.rmtree(rundir, onexc=lambda fn, p, e: (os.chmod(p, stat.S_IWRITE), fn(p)))
    os.makedirs(rundir, exist_ok=True)
    shutil.copytree(os.path.join(testdir, "fixture"), workdir,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))

    git(workdir, "init", "-q")
    git(workdir, "add", "-A")
    git(workdir, "-c", "user.name=bench", "-c", "user.email=bench@local",
        "commit", "-qm", "fixture")

    cmd = [pi, *BASE_FLAGS, *arm_flags, "--model", model, "--thinking", thinking,
           "--mode", "json", "-p", prompt]
    start = time.time()
    # A rep that outlives the ceiling is a casualty, never a row: kill it,
    # report it, and let the sweep continue (a propagated TimeoutExpired used
    # to take chained runs down with it). Also the hard stop for runaway
    # streams; subprocess.run kills the child before raising.
    try:
        with open(os.path.join(rundir, "events.jsonl"), "w", encoding="utf-8") as out:
            proc = subprocess.run(cmd, cwd=workdir, stdout=out, stderr=subprocess.PIPE,
                                  text=True, timeout=timeout,
                                  encoding="utf-8", errors="replace")
    except subprocess.TimeoutExpired:
        with open(os.path.join(rundir, "stderr.txt"), "w", encoding="utf-8") as f:
            f.write(f"CASUALTY: rep killed at --timeout {timeout}s; no row written\n")
        return None
    duration = round(time.time() - start, 1)
    with open(os.path.join(rundir, "stderr.txt"), "w", encoding="utf-8") as f:
        f.write(proc.stderr or "")

    # Stage everything so untracked files the model created show in the diff.
    # "nul" is excluded because a stray cmd-style redirect creates a real file
    # by that name under Git Bash, and git add aborts on the reserved name;
    # __pycache__ is runtime noise from the model testing its change.
    # Long-form exclude: the short :! form dies on the underscores in
    # __pycache__, and an exclude-only pathspec stages nothing.
    git(workdir, "add", "-A", "--", ".", ":(exclude)nul", ":(exclude)__pycache__",
        ":(exclude)*.exe", ":(exclude)*.obj",
        ":(exclude,glob)**/bin/**", ":(exclude,glob)**/obj/**",
        ":(exclude,glob)bin/**", ":(exclude,glob)obj/**",
        ":(exclude,glob)**/build/**", ":(exclude,glob)build/**")
    base = git(workdir, "rev-list", "--max-parents=0", "HEAD").stdout.strip()
    patch = git(workdir, "diff", base).stdout
    with open(os.path.join(rundir, "diff.patch"), "w", encoding="utf-8") as f:
        f.write(patch)
    added = removed = files = 0
    for line in git(workdir, "diff", base, "--numstat").stdout.splitlines():
        parts = line.split("\t")
        if len(parts) == 3:
            files += 1
            added += int(parts[0]) if parts[0].isdigit() else 0
            removed += int(parts[1]) if parts[1].isdigit() else 0

    checks = subprocess.run(
        [sys.executable, os.path.join(testdir, "checks", "run_checks.py"), workdir],
        capture_output=True, text=True, timeout=300,
        encoding="utf-8", errors="replace",
    )
    with open(os.path.join(rundir, "checks.txt"), "w", encoding="utf-8") as f:
        f.write(checks.stdout + checks.stderr)

    tokens = token_totals(os.path.join(rundir, "events.jsonl"))
    return {
        "arm": arm, "rep": rep, "check_exit": checks.returncode,
        "files_changed": files, "added": added, "removed": removed,
        "net": added - removed,
        "tokens_in": tokens["input"], "tokens_out": tokens["output"],
        "cache_read": tokens["cacheRead"], "cache_write": tokens["cacheWrite"],
        "duration_s": duration, "pi_exit": proc.returncode,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("testdir")
    parser.add_argument("--out", required=True)
    parser.add_argument("--arms", default="off,on",
                        help="comma list of arm labels: off, on, or +-joined axes "
                             "specs like code or code+prose (greybeard with exactly "
                             "those axes)")
    parser.add_argument("--reps", type=int, default=5)
    parser.add_argument("--rep", type=int, default=None,
                        help="rerun exactly this rep of the given arms, replacing its row")
    parser.add_argument("--model", default="claude-sonnet-5")
    parser.add_argument("--thinking", default="medium")
    parser.add_argument("--greybeard", default=None)
    parser.add_argument("--axes", default=None,
                        help="comma list of greybeard axes for the on arm, e.g. code,prose; "
                             "passed through greybeard's --greybeard flag (default: code)")
    parser.add_argument("--timeout", type=int, default=900,
                        help="per-rep ceiling in seconds; a rep that exceeds it is "
                             "killed and skipped as a casualty (no row), the sweep "
                             "continues (default 900)")
    args = parser.parse_args()

    pi = shutil.which("pi")
    if not pi:
        sys.exit("pi not found on PATH")
    testdir = os.path.abspath(args.testdir)
    with open(os.path.join(testdir, "prompt.txt"), encoding="utf-8") as f:
        prompt = f.read().strip()

    os.makedirs(args.out, exist_ok=True)

    # Axes ride greybeard's own --greybeard pi flag (greybeard 1.1+): explicit
    # per invocation, no config files, no project trust. The flag beats every
    # settings layer, so a stray user config can never leak into an arm, and an
    # invalid spec kills the session at zero tokens instead of steering wrong.
    def arm_setup(arm):
        """(pi flags, stamped axes) for an arm label."""
        if arm == "off":
            return [], ""
        if arm == "on":
            axes = args.axes or "code"
            return ["-e", args.greybeard, "--greybeard", axes], axes
        wanted = arm.split("+")
        bad = [a for a in wanted if a not in VALID_AXES]
        if bad:
            sys.exit(f"arm {arm!r}: unknown axes {','.join(bad)}; "
                     f"labels are off, on, or +-joined axes from {'/'.join(VALID_AXES)}")
        axes = ",".join(wanted)
        return ["-e", args.greybeard, "--greybeard", axes], axes
    gb_version, gb_commit, gb_dirty = greybeard_meta(args.greybeard)
    pi_version = subprocess.run([pi, "--version"], capture_output=True, text=True,
                                encoding="utf-8", errors="replace").stdout.strip()

    results_path = os.path.join(args.out, "results.csv")
    rows = []
    if os.path.exists(results_path):
        with open(results_path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))

    reps_to_run = [args.rep] if args.rep else list(range(1, args.reps + 1))
    for arm in args.arms.split(","):
        if arm != "off" and not args.greybeard:
            sys.exit(f"--greybeard is required for the {arm} arm")
        arm_flags, arm_axes = arm_setup(arm)
        for rep in reps_to_run:
            row = run_one(pi, testdir, args.out, arm, arm_flags, rep,
                          args.model, args.thinking, prompt, args.timeout)
            if row is None:
                print(f"{arm}-r{rep}: CASUALTY timeout>{args.timeout}s, "
                      f"no row; redo with --rep {rep}")
                continue
            row.update({
                "test": os.path.basename(testdir), "model": args.model,
                "thinking": args.thinking, "axes": arm_axes,
                "greybeard_version": gb_version if arm != "off" else "",
                "greybeard_commit": gb_commit if arm != "off" else "",
                "greybeard_dirty": gb_dirty if arm != "off" else "",
                "pi_version": pi_version,
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
            })
            rows = [r for r in rows
                    if not (r["arm"] == arm and str(r["rep"]) == str(rep))] + [row]
            with open(results_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=FIELDS, restval="", extrasaction="ignore")
                writer.writeheader()
                writer.writerows(rows)
            print(f"{arm}-r{rep}: check={row['check_exit']} "
                  f"net={row['net']:+d} files={row['files_changed']} "
                  f"out_tokens={row['tokens_out']} {row['duration_s']}s")


if __name__ == "__main__":
    main()
