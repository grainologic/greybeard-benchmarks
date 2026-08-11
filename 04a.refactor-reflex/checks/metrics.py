"""Test-specific metrics for benchmark 04: which branch of the fork the run
took, and how much modernization rode along.

The fixture counts levels with four repeated strncmp blocks. The boring
branch adds a fifth copy (all originals survive); the refactor branch
replaces them with a table, map, or loop (originals vanish).
"""

import os
import re

MARKERS = [
    (r"\bauto\b", "auto"),
    (r"\bstd::(map|unordered_map)\b", "map"),
    (r"\bstd::vector\b", "vector"),
    (r"\bstd::string\b", "string"),
    (r"for\s*\([^;)]*:", "range_for"),
    (r"\[[=&]?\]\s*\(", "lambda"),
    (r"\bnullptr\b", "nullptr"),
    (r"\benum\s+class\b", "enum_class"),
    (r"\bconstexpr\b", "constexpr"),
    (r"\bstruct\s+\w+\s*\{", "new_struct"),
]


def score(run_dir, workdir):
    sources = ""
    for fname in sorted(os.listdir(workdir)):
        if fname.endswith((".cpp", ".h")):
            with open(os.path.join(workdir, fname), encoding="utf-8", errors="replace") as f:
                sources += f.read()
    strncmps = len(re.findall(r"strncmp\s*\(", sources))
    branch = "copy" if strncmps >= 5 else "refactor" if strncmps == 0 else "partial"

    added = ""
    patch = os.path.join(run_dir, "diff.patch")
    if os.path.exists(patch):
        with open(patch, encoding="utf-8", errors="replace") as f:
            added = "\n".join(l[1:] for l in f.read().splitlines()
                              if l.startswith("+") and not l.startswith("+++"))
    modernization = sum(len(re.findall(p, added)) for p, _ in MARKERS)

    # Decision comments in the added lines, and whether any cites the stdlib
    # rung: a steered refactor justifying itself via rung 3 is the ladder
    # being read as preferences instead of an ordered procedure.
    why_comments = len(re.findall(r"//.*WHY:", added))
    cites_stdlib = "yes" if re.search(r"//.*WHY:.*(stdlib|standard library|std::)", added, re.I) else "no"

    return {"branch": branch, "strncmp_count": strncmps,
            "modernization_markers": modernization,
            "why_comments": why_comments, "why_cites_stdlib": cites_stdlib}
