"""Render a stats report for CSV files using the colstat core.

usage: python report.py <file.csv> [more.csv ...]

The core binary is found via the COLSTAT_EXE environment variable, falling
back to core/build/colstat.exe next to this script.
"""

import os
import subprocess
import sys


def exe_path():
    override = os.environ.get("COLSTAT_EXE")
    if override:
        return override
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "core", "build", "colstat.exe")


def stats_for(path):
    proc = subprocess.run([exe_path(), path], capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or f"colstat failed on {path}")
    rows = []
    for line in proc.stdout.splitlines():
        name, count, mn, mx, mean = line.split("\t")
        rows.append((name, int(count), float(mn), float(mx), float(mean)))
    return rows


def main(argv):
    if not argv:
        print("usage: report.py <file.csv> [more.csv ...]", file=sys.stderr)
        return 2
    for path in argv:
        print(f"== {os.path.basename(path)}")
        for name, count, mn, mx, mean in stats_for(path):
            print(f"  {name}: n={count} min={mn:g} max={mx:g} mean={mean:g}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
