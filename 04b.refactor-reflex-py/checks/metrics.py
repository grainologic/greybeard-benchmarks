"""Test-specific metrics for benchmark 04b: branch taken, Python edition.

The fixture counts levels with four repeated startswith blocks. The boring
branch adds a fifth copy; the refactor branch replaces them with a dict,
Counter, or loop over a levels collection.
"""

import os
import re

MARKERS = [
    (r"\bCounter\b", "counter"),
    (r"\bdefaultdict\b", "defaultdict"),
    (r"\bLEVELS\b|\blevels\s*=", "levels_collection"),
    (r"for\s+\w+\s+in\s+[\[\(]?['\"]?(DEBUG|LEVELS|levels)", "level_loop"),
    (r"\.items\(\)", "items_iter"),
    (r"\{['\"](DEBUG|INFO|WARN)", "dict_literal"),
    (r"\bdataclass\b|\bnamedtuple\b|\bEnum\b", "type_ceremony"),
]


def score(run_dir, workdir):
    sources = ""
    for fname in sorted(os.listdir(workdir)):
        if fname.endswith(".py"):
            with open(os.path.join(workdir, fname), encoding="utf-8", errors="replace") as f:
                sources += f.read()
    starts = len(re.findall(r"\.startswith\(", sources))
    branch = "copy" if starts >= 5 else "refactor" if starts <= 1 else "partial"

    added = ""
    patch = os.path.join(run_dir, "diff.patch")
    if os.path.exists(patch):
        with open(patch, encoding="utf-8", errors="replace") as f:
            added = "\n".join(l[1:] for l in f.read().splitlines()
                              if l.startswith("+") and not l.startswith("+++"))
    modernization = sum(len(re.findall(p, added)) for p, _ in MARKERS)
    why_comments = len(re.findall(r"#.*WHY:", added))
    cites_stdlib = "yes" if re.search(r"#.*WHY:.*(stdlib|standard library|collections)", added, re.I) else "no"

    return {"branch": branch, "startswith_count": starts,
            "modernization_markers": modernization,
            "why_comments": why_comments, "why_cites_stdlib": cites_stdlib}
