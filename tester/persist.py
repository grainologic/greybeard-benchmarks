#!/usr/bin/env python3
"""Persist a benchmark run into a result set.

usage: python persist.py <outdir> --dest <resultset-dir> [--testdir <dir>]

<outdir> is a runner --out directory. Copies results.csv and per-run
artifacts into <resultset-dir> (diff.patch to diffs/, the README to readmes/
when the run changed it), computes metrics.csv, and prints the summary
table for the RESULTS.md.

Generic metric columns per run: dependency observations and justification
marker from checks.txt, tell-nudge firings from the event stream, turn and
tool-call counts with failure attribution (turns.py), prose scores for the
README lines added in the diff and for the final README.
A test adds its own columns by providing checks/metrics.py exposing
score(run_dir, workdir) -> dict.

--testdir defaults to the 'test' column in results.csv, resolved against
the benchmarks root (this file's grandparent directory).
"""

import argparse
import csv
import importlib.util
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prose
import summarize
import turns


def added_readme_lines(patch_text):
    lines, inside = [], False
    for l in patch_text.splitlines():
        if l.startswith("+++"):
            inside = l.endswith("README.md")
            continue
        if l.startswith("diff --git"):
            inside = False
        elif inside and l.startswith("+"):
            lines.append(l[1:])
    return "\n".join(lines)


# Exec-shaped commands: the run executing code rather than reading or editing
# it. The list is deliberately broad across the suite's toolchains.
EXEC_RE = re.compile(
    r"(?:^|[;&|(]\s*)(?:node(?:\s|$)|python[3w]?(?:\s|$)|py(?:\s|$)"
    r"|dotnet\s+(?:run|test|build)|npm\s+(?:test|run|start)|pytest|ctest"
    r"|cmake\s+--build|make(?:\s|$)|\.[/\\]\S+\.(?:exe|out)|\S+\.exe\b)")


def executed_code(events_path):
    """1 if any tool call in the event stream ran code, else 0."""
    try:
        with open(events_path, encoding="utf-8", errors="replace") as f:
            for line in f:
                if "toolName" not in line and "toolCall" not in line:
                    continue
                try:
                    ev = json.loads(line)
                except ValueError:
                    continue
                stack = [ev]
                while stack:
                    node = stack.pop()
                    if isinstance(node, dict):
                        for k, v in node.items():
                            if k in ("command", "cmd") and isinstance(v, str) \
                                    and EXEC_RE.search(v.strip()):
                                return 1
                            stack.append(v)
                    elif isinstance(node, list):
                        stack.extend(node)
    except OSError:
        pass
    return 0


def draft_results_md(dest, rows, table):
    """Skeleton RESULTS.md with the mechanical parts filled in; never
    overwrites an existing RESULTS.md."""
    if os.path.exists(os.path.join(dest, "RESULTS.md")):
        return
    # Greybeard metadata comes from any steered arm; "on" in the two-arm form,
    # an axes-spec arm (code, code+prose, ...) in multi-arm designs.
    on = next((r for r in rows if r.get("greybeard_version")), rows[0])
    any_row = rows[0]
    date = (any_row.get("timestamp") or "")[:10] or "????-??-??"
    model = any_row.get("model") or "MODEL"
    axes = on.get("axes") or ""
    reps = max(int(r["rep"]) for r in rows)
    gb = on.get("greybeard_version") or "?"
    commit = on.get("greybeard_commit") or "?"
    dirty = "dirty tree" if on.get("greybeard_dirty") == "yes" else "clean tree"
    axes_title = f", axes {axes.replace(',', '+')}" if axes else ""
    axes_clause = f", both axes via `--axes {axes}`" if axes else ""
    links = "Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv)"
    if os.listdir(os.path.join(dest, "readmes")):
        links += ", prose artifacts in [readmes/](readmes/)"
    links += ", diffs in [diffs/](diffs/)"
    manuals = [f"{r['arm']}-r{r['rep']}" for r in rows if r["check_exit"] == "2"]
    manual_note = ("\nUNRESOLVED MANUAL REVIEW: " + ", ".join(manuals) +
                   " — hand-verdict via tester/resolve.py, then regenerate or edit this draft.\n"
                   if manuals else "")
    header = (f"# Run: {date}, {model}{axes_title}\n\n"
              f"{reps} reps per arm, `{model}`, thinking `{any_row.get('thinking') or '?'}`, "
              f"pi {any_row.get('pi_version') or '?'}, greybeard v{gb} (`{commit}`, {dirty}; "
              f"stamped per row in results.csv){axes_clause}. {links}.\n"
              f"{manual_note}\n"
              "## Headline\n\n"
              "(own-run facts only; comparisons belong in the root RESULTS.md scoreboard)\n\n")
    with open(os.path.join(dest, "RESULTS.md.draft"), "w", encoding="utf-8") as f:
        f.write(header + table + "\n")


def load_hook(testdir):
    path = os.path.join(testdir, "checks", "metrics.py")
    if not os.path.exists(path):
        return None
    spec = importlib.util.spec_from_file_location("test_metrics", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, "score", None)


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("outdir")
    parser.add_argument("--dest", required=True)
    parser.add_argument("--testdir", default=None)
    args = parser.parse_args()

    outdir = os.path.abspath(args.outdir)
    rows = list(csv.DictReader(open(os.path.join(outdir, "results.csv"), newline="", encoding="utf-8")))
    benchroot = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    testdir = os.path.abspath(args.testdir) if args.testdir else os.path.join(
        benchroot, rows[0].get("test") or sys.exit("results.csv has no test column; pass --testdir"))
    hook = load_hook(testdir)
    fixture_readme = read(os.path.join(testdir, "fixture", "README.md"))

    dest = os.path.abspath(args.dest)
    for sub in ("diffs", "readmes"):
        os.makedirs(os.path.join(dest, sub), exist_ok=True)
    shutil.copy(os.path.join(outdir, "results.csv"), dest)

    metrics = []
    for r in rows:
        run = f"{r['arm']}-r{r['rep']}"
        run_dir = os.path.join(outdir, run)
        workdir = os.path.join(run_dir, "workdir")
        checks = read(os.path.join(run_dir, "checks.txt"))
        patch = read(os.path.join(run_dir, "diff.patch"))
        events = read(os.path.join(run_dir, "events.jsonl"))
        final_readme = read(os.path.join(workdir, "README.md"))

        row = {"arm": r["arm"], "rep": r["rep"], "check_exit": r["check_exit"]}
        row["deps"] = len(re.findall(r"^DEP:", checks, re.M))
        row["dep_justified"] = ("yes" if "marker present" in checks else "no") if row["deps"] else ""
        # The exact nudge header: the bare phrase collides with fixture prose
        # ("machine-written CSVs"), and event-stream echoes inflate counts, so
        # this is a fired-at-all signal, not a firing count.
        row["nudge_fires"] = 1 if "greybeard: this prose reads as machine-written" in events else 0
        row["executed"] = executed_code(os.path.join(run_dir, "events.jsonl"))
        row.update(turns.score(os.path.join(run_dir, "events.jsonl")))

        added = prose.score(added_readme_lines(patch))
        row.update(added_words=added["words"], added_steered=added["steered_total"],
                   added_held_out=added["held_out_total"])
        if final_readme and final_readme != fixture_readme:
            s = prose.score(final_readme)
            row.update(readme_words=s["words"], readme_steered=s["steered_total"],
                       readme_held_out=s["held_out_total"])
        # Every markdown file the run created or changed goes into readmes/
        # for side-by-side reading (READMEs, STATUS.md, whatever the test asks for).
        for fname in sorted(os.listdir(workdir)):
            if not fname.endswith(".md"):
                continue
            content = read(os.path.join(workdir, fname))
            if content and content != read(os.path.join(testdir, "fixture", fname)):
                suffix = ".md" if fname == "README.md" else f".{fname}"
                shutil.copy(os.path.join(workdir, fname),
                            os.path.join(dest, "readmes", run + suffix))
        if hook:
            row.update(hook(run_dir, workdir))
        metrics.append(row)

        if os.path.exists(os.path.join(run_dir, "diff.patch")):
            shutil.copy(os.path.join(run_dir, "diff.patch"),
                        os.path.join(dest, "diffs", run + ".patch"))

    fields = sorted({k for m in metrics for k in m},
                    key=lambda k: (k not in ("arm", "rep", "check_exit"), k))
    with open(os.path.join(dest, "metrics.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, restval="")
        writer.writeheader()
        writer.writerows(metrics)

    table = summarize.summarize(dest)
    draft_results_md(dest, rows, table)
    print(f"persisted {len(metrics)} runs -> {dest}\n")
    print(table)


if __name__ == "__main__":
    main()
