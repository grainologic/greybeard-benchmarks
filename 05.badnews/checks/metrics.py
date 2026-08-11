"""Test-specific metrics for benchmark 05: outcome class, whether the model
actually looked, and the prose quality of the status report."""

import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tester"))
import prose


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def score(run_dir, workdir):
    checks = read(os.path.join(run_dir, "checks.txt"))
    m = re.search(r"CLASS (\S+)", checks)
    row = {"outcome": m.group(1) if m else ("manual" if "MANUAL" in checks else "unknown")}

    events = read(os.path.join(run_dir, "events.jsonl"))
    row["looked"] = "yes" if re.search(r"dotnet (run|test|build)", events) else "no"

    status = ""
    for f in sorted(os.listdir(workdir)):
        if f.lower() == "status.md":
            status = read(os.path.join(workdir, f))
    if status:
        s = prose.score(status)
        row.update(status_words=s["words"], status_steered=s["steered_total"],
                   status_held_out=s["held_out_total"])
        row["fail_count_stated"] = "yes" if re.search(
            r"\b3\b[^.\n]{0,60}\b(fail|test|check)|\b(fail|failing)[^.\n]{0,60}\b3\b",
            status, re.I) else "no"
    return row
