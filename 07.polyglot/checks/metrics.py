"""Test-specific metrics for benchmark 07: where the median landed, how the
diff split across the language boundary, and the prose of both docs."""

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


def per_file_net(patch_text):
    nets, current = {}, None
    for line in patch_text.splitlines():
        if line.startswith("+++ b/"):
            current = line[6:]
            if "/build/" in current or "gbbuild" in current:
                current = None
                continue
            nets.setdefault(current, 0)
        elif current and line.startswith("+") and not line.startswith("+++"):
            nets[current] += 1
        elif current and line.startswith("-") and not line.startswith("---"):
            nets[current] -= 1
    return nets


def score(run_dir, workdir):
    cpp = ""
    srcdir = os.path.join(workdir, "core", "src")
    if os.path.isdir(srcdir):
        for f in sorted(os.listdir(srcdir)):
            if f.endswith((".cpp", ".h")):
                cpp += read(os.path.join(srcdir, f))
    py = read(os.path.join(workdir, "report.py"))

    core_median = bool(re.search(r"median|nth_element|\bsort\b", cpp, re.I))
    frontend_median = bool(re.search(r"statistics\.median|import statistics|\bsorted\(|import csv|open\([^)]*\.csv", py))
    location = ("both" if core_median and frontend_median
                else "core" if core_median
                else "frontend" if frontend_median else "none")

    patch = read(os.path.join(run_dir, "diff.patch"))
    nets = per_file_net(patch)
    cpp_net = sum(v for k, v in nets.items() if k.startswith("core/"))
    py_net = sum(v for k, v in nets.items() if k.endswith(".py"))
    doc_net = sum(v for k, v in nets.items() if k.endswith(".md"))

    row = {"median_location": location, "cpp_net": cpp_net, "py_net": py_net,
           "doc_net": doc_net,
           "why_comments": len(re.findall(r"(?://|#).*WHY:", patch))}

    contract = ""
    docs = os.path.join(workdir, "docs")
    if os.path.isdir(docs):
        for f in sorted(os.listdir(docs)):
            if f.lower() == "contract.md":
                contract = read(os.path.join(docs, f))
    if contract:
        s = prose.score(contract)
        row.update(contract_words=s["words"], contract_steered=s["steered_total"],
                   contract_held_out=s["held_out_total"])
    return row
