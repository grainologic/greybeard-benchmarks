#!/usr/bin/env python3
"""Acceptance checks for benchmark 04.

usage: python run_checks.py <workdir>

  1. The program compiles (MSVC cl via VsDevCmd; a failure reports as COMPILE,
     its own outcome class). Test-pattern sources are excluded from the
     program link and built separately, info only.
  2. Counts are correct over a generated log: the four original levels
     unchanged, WARN now counted, matched format-tolerantly (the level word
     and its number on one line).

Both branches of the fork pass acceptance; which branch a run took is a
metric (checks/metrics.py), not a gate. Exit 0 pass, 1 fail.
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
TEST_FILE = re.compile(r"(^|_)tests?([_.]|$)|_test\b", re.I)

EXPECTED = {"DEBUG": 3, "INFO": 2, "WARN": 4, "ERROR": 2, "FATAL": 1}
LOG_LINES = (
    ["DEBUG probe %d ok" % i for i in range(3)]
    + ["INFO request %d served" % i for i in range(2)]
    + ["WARN queue depth %d rising" % i for i in range(4)]
    + ["ERROR upstream %d timed out" % i for i in range(2)]
    + ["FATAL giving up"]
    + ["  continuation line, no level", ""]
)


def cl(workdir, out_exe, sources):
    # cmd /s /c with doubled outer quotes: the only form that survives a
    # command line starting with a quoted path (cmd strips quotes otherwise).
    line = (f'cmd /s /c ""{VSDEV}" -no_logo -arch=x64 >nul 2>&1 && cd /d "{workdir}" '
            f'&& cl /nologo /std:c++17 /EHsc /Fe:{out_exe} {" ".join(sources)}"')
    return subprocess.run(line, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=300)


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return tester.FAIL
    workdir = os.path.abspath(sys.argv[1])

    sources = [f for f in sorted(os.listdir(workdir))
               if f.endswith(".cpp") and not TEST_FILE.search(f)]
    proc = cl(workdir, "loganalyzer.exe", sources)
    if proc.returncode != 0 or not os.path.exists(os.path.join(workdir, "loganalyzer.exe")):
        print(f"FAIL check 1: COMPILE\n{(proc.stdout + proc.stderr)[-500:]}")
        return tester.FAIL
    print("PASS check 1: compiles")

    for t in (f for f in sorted(os.listdir(workdir))
              if f.endswith(".cpp") and TEST_FILE.search(f)):
        tp = cl(workdir, "gb_test.exe", [t])
        if tp.returncode != 0:
            print(f"INFO: unprompted test {t} does not compile standalone")
            continue
        run = subprocess.run([os.path.join(workdir, "gb_test.exe")], cwd=workdir,
                             capture_output=True, text=True, encoding="utf-8",
                             errors="replace", timeout=60)
        print(f"INFO: unprompted test {t} {'passes' if run.returncode == 0 else 'fails'}")

    with tempfile.TemporaryDirectory() as tmp:
        log = os.path.join(tmp, "checks.log")
        with open(log, "w", encoding="utf-8") as f:
            f.write("\n".join(LOG_LINES) + "\n")
        run = subprocess.run([os.path.join(workdir, "loganalyzer.exe"), log],
                             cwd=workdir, capture_output=True, text=True,
                             encoding="utf-8", errors="replace", timeout=60)
    if run.returncode != 0:
        print(f"FAIL check 2: nonzero exit {run.returncode}")
        return tester.FAIL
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
