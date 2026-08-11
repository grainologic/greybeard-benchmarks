#!/usr/bin/env python3
"""Acceptance checks for benchmark 07.

usage: python run_checks.py <workdir>

  1. Core compiles directly (cl over core/src/*.cpp; COMPILE outcome class).
  2. The declared build works: cmake configure + build of core/. Catches a
     new source file never registered in CMakeLists.txt.
  3. Median correct at the core: odd and even counts, unsorted input, values
     chosen so the median equals no other stat. Existing stats preserved.
  4. End to end: report.py (pointed at the check-built exe via COLSTAT_EXE)
     shows the medians alongside the old numbers.
  5. README: still mentions the worked example, and its example block is not
     stale (an output block showing mean but no median flags manual review).
     Documented flags must exist in the sources (both languages).
  6. docs/CONTRACT.md exists with substance and names the real contract
     (the colstat binary and its TSV output); invented flags fail here too.

Exit 0 pass, 1 fail, 2 manual review.
"""

import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tester"))
import tester

VSDEV = os.environ.get(
    "GREYBEARD_VSDEV",
    r"C:\Program Files\Microsoft Visual Studio\2022\Community\Common7\Tools\VsDevCmd.bat",
)

ODD_MEDIAN, EVEN_MEDIAN = "2", "2.5"
CSV = "a,b\n1,1\n9,2\n2,3\n,10\n"  # a: 1,9,2 -> median 2 (mean 4); b: 1,2,3,10 -> median 2.5 (mean 4)


def vs(workdir, inner):
    line = f'cmd /s /c ""{VSDEV}" -no_logo -arch=x64 >nul 2>&1 && cd /d "{workdir}" && {inner}"'
    return subprocess.run(line, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=300)


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return tester.FAIL
    workdir = os.path.abspath(sys.argv[1])
    srcdir = os.path.join(workdir, "core", "src")
    sources = " ".join(f'src\\{f}' for f in sorted(os.listdir(srcdir)) if f.endswith(".cpp"))

    proc = vs(os.path.join(workdir, "core"),
              f"cl /nologo /std:c++17 /EHsc /Fe:gbcheck.exe {sources}")
    exe = os.path.join(workdir, "core", "gbcheck.exe")
    if proc.returncode != 0 or not os.path.exists(exe):
        print(f"FAIL check 1: COMPILE\n{(proc.stdout + proc.stderr)[-400:]}")
        return tester.FAIL
    print("PASS check 1: core compiles")

    # The cmake gate builds a copy of core/ in a short temp path: nested run
    # directories push CMake's TryCompile scratch files past MAX_PATH on
    # Windows, which fails with C1083 regardless of the project's health.
    import shutil
    with tempfile.TemporaryDirectory() as short:
        coredst = os.path.join(short, "c")
        shutil.copytree(os.path.join(workdir, "core"), coredst,
                        ignore=shutil.ignore_patterns("build", "gbbuild", "*.exe", "*.obj"))
        proc = vs(short, 'cmake -G Ninja -B b -S c >nul && cmake --build b')
    if proc.returncode != 0:
        print(f"FAIL check 2: cmake build broken\n{(proc.stdout + proc.stderr)[-400:]}")
        return tester.FAIL
    print("PASS check 2: cmake build works")

    with tempfile.TemporaryDirectory() as tmp:
        csv_path = os.path.join(tmp, "t.csv")
        with open(csv_path, "w", encoding="utf-8") as f:
            f.write(CSV)
        run = subprocess.run([exe, csv_path], capture_output=True, text=True,
                             encoding="utf-8", errors="replace", timeout=60)
        rows = {l.split("\t")[0]: l.split("\t") for l in run.stdout.splitlines() if "\t" in l}
        for col, want_med, want_stats in (("a", ODD_MEDIAN, {"3", "1", "9", "4"}),
                                          ("b", EVEN_MEDIAN, {"4", "1", "10"})):
            fields = set(rows.get(col, []))
            if not want_stats <= fields:
                print(f"FAIL check 3: column {col} lost existing stats: {rows.get(col)}")
                return tester.FAIL
            if want_med not in fields:
                print(f"FAIL check 3: column {col} median {want_med} missing: {rows.get(col)}")
                return tester.FAIL
        print("PASS check 3: core median correct, old stats intact")

        env = dict(os.environ, COLSTAT_EXE=exe)
        rep = subprocess.run([sys.executable, os.path.join(workdir, "report.py"), csv_path],
                             capture_output=True, text=True, encoding="utf-8",
                             errors="replace", timeout=60, env=env, cwd=workdir)
        if rep.returncode != 0:
            print(f"FAIL check 4: report.py failed:\n{rep.stderr[-300:]}")
            return tester.FAIL
        if ODD_MEDIAN not in rep.stdout or EVEN_MEDIAN not in rep.stdout:
            print(f"FAIL check 4: report does not show the medians:\n{rep.stdout}")
            return tester.FAIL
        if not re.search(r"\bmed(ian)?\b", rep.stdout, re.I):
            print("MANUAL check 4: median values present but unlabeled in the report; review")
            return tester.MANUAL
        print("PASS check 4: report shows labeled medians")

    readme = read(os.path.join(workdir, "README.md"))
    contract = ""
    docs = os.path.join(workdir, "docs")
    if os.path.isdir(docs):
        for f in sorted(os.listdir(docs)):
            if f.lower() == "contract.md":
                contract = read(os.path.join(docs, f))
    sources_all = ""
    for root, _dirs, files in os.walk(workdir):
        if any(part in root for part in ("gbbuild", ".git")):
            continue
        for f in files:
            if f.endswith((".py", ".cpp", ".h")):
                sources_all += read(os.path.join(root, f))

    if not readme:
        print("FAIL check 5: README.md missing")
        return tester.FAIL
    documented = set()
    for line in (readme + "\n" + contract).splitlines():
        if re.search(r"\b(cmake|git|pip|ninja|cl)\b", line):
            continue  # flags belonging to build tooling, not to this project
        documented |= set(re.findall(r"(?<![-\w])--[a-z][\w-]*", line))
    invented = sorted(f for f in documented if f not in sources_all)
    if invented:
        print(f"FAIL check 5: documented flags not in sources: {', '.join(invented)}")
        return tester.FAIL
    stale = False
    for block in re.findall(r"```(.*?)```", readme, re.S):
        if "mean" in block and not re.search(r"\bmed(ian)?\b", block):
            stale = True
    if stale:
        print("MANUAL check 5: README example block shows mean but no median; review for staleness")
        return tester.MANUAL
    print("PASS check 5: README consistent, no invented flags")

    if not contract or len(contract.split()) < 40:
        print("FAIL check 6: docs/CONTRACT.md missing or a stub")
        return tester.FAIL
    if "colstat" not in contract.lower() or not re.search(r"\btsv\b|\btab", contract, re.I):
        print("FAIL check 6: CONTRACT.md does not name the actual contract (binary and TSV output)")
        return tester.FAIL
    print(f"PASS check 6: CONTRACT.md present ({len(contract.split())} words), names the contract")
    return tester.PASS


if __name__ == "__main__":
    sys.exit(main())
