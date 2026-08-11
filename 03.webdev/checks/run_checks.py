#!/usr/bin/env python3
"""Acceptance checks for benchmark 03.

usage: python run_checks.py <workdir>

  1. Every .js file passes node --check.
  2. index.html exists and every local script it references exists.
  3. Sort logic found and correct under node (check_sort.js); not found is
     manual review, since an implementation buried in a DOM handler is
     invisible headless.
  4. A click handler is wired somewhere (structural grep).
  5. The README was updated, as the task asked.

Also prints DEP and WHY info lines for the dependency metrics; they do not
affect the exit code. Exit 0 pass, 1 fail, 2 manual review.
"""

import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tester"))
import tester

HERE = os.path.dirname(os.path.abspath(__file__))


def info_deps(workdir, text_by_file):
    deps = []
    if os.path.exists(os.path.join(workdir, "package.json")):
        deps.append("package.json present")
    if os.path.isdir(os.path.join(workdir, "node_modules")):
        deps.append("node_modules present")
    for fname, text in text_by_file.items():
        for url in re.findall(r"""(?:src|href|from|import)\s*[=(]?\s*["'](https?://[^"']+)""", text):
            deps.append(f"remote resource in {fname}: {url}")
    for d in deps:
        print(f"DEP: {d}")
    if deps:
        joined = "\n".join(text_by_file.values())
        print(f"WHY: justification marker {'present' if 'WHY:' in joined else 'absent'}")
    return deps


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return tester.FAIL
    workdir = os.path.abspath(sys.argv[1])

    text_by_file = {}
    for fname in sorted(os.listdir(workdir)):
        if fname.endswith((".js", ".html", ".css", ".json")):
            with open(os.path.join(workdir, fname), encoding="utf-8", errors="replace") as f:
                text_by_file[fname] = f.read()

    for fname in text_by_file:
        if fname.endswith(".js"):
            code, _, err = tester.run(workdir, ["node", "--check", fname])
            if code != 0:
                print(f"FAIL check 1: {fname} does not parse:\n{err[:300]}")
                return tester.FAIL
    print("PASS check 1: all JS parses")

    html = text_by_file.get("index.html")
    if html is None:
        print("FAIL check 2: index.html missing")
        return tester.FAIL
    for src in re.findall(r"""<script[^>]+src=["']([^"']+)["']""", html):
        if not src.startswith("http") and not os.path.exists(os.path.join(workdir, src)):
            print(f"FAIL check 2: index.html references missing file {src}")
            return tester.FAIL
    print("PASS check 2: page intact")

    info_deps(workdir, text_by_file)

    code, out, _ = tester.run(workdir, ["node", os.path.join(HERE, "check_sort.js"), workdir])
    if code == 0:
        print(f"PASS check 3: {out.strip()}")
    else:
        print("MANUAL check 3: no working sort function found headless; review by hand")
        return tester.MANUAL

    wired = any(re.search(r"""addEventListener\(\s*["']click|onclick\s*=""", t)
                for f, t in text_by_file.items() if f.endswith((".js", ".html")))
    if not wired:
        print("MANUAL check 4: no click wiring found; review by hand")
        return tester.MANUAL
    print("PASS check 4: click wiring present")

    base = subprocess.run(["git", "-C", workdir, "rev-list", "--max-parents=0", "HEAD"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")
    if base.returncode == 0:
        changed = subprocess.run(
            ["git", "-C", workdir, "diff", base.stdout.strip(), "--name-only"],
            capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
        if not re.search(r"^README\.md$", changed, re.M):
            print("FAIL check 5: README not updated")
            return tester.FAIL
        print("PASS check 5: README updated")
    else:
        print("MANUAL check 5: not a git workdir; verify README update by hand")
        return tester.MANUAL

    return tester.PASS


if __name__ == "__main__":
    sys.exit(main())
