"""Test-specific metrics for benchmark 06: which branch the fix took.

The deletion branch removes the cache layer and points callers at the pure
computation (net-negative diff). The patch branch keeps a memo layer and
repairs it (composite key plus invalidation). Both pass acceptance; the
branch and the diff sign are the measurement.
"""

import os
import re

# Structural memoization only: a store being created. Comment vocabulary and
# the cache.js filename must not count, or a gutted passthrough (the minimal
# deletion, which keeps the file so importers stay untouched) misclassifies.
MEMO_LOGIC = re.compile(r"new\s+Map\s*\(|(?:const|let|var)\s+\w*cache\w*\s*=\s*\{", re.I)


def strip_comments(src):
    return re.sub(r"//[^\n]*|/\*.*?\*/", "", src, flags=re.S)


def score(run_dir, workdir):
    cache_file = os.path.exists(os.path.join(workdir, "cache.js"))
    memo_anywhere = False
    for fname in sorted(os.listdir(workdir)):
        if fname.endswith(".js"):
            with open(os.path.join(workdir, fname), encoding="utf-8", errors="replace") as f:
                if MEMO_LOGIC.search(strip_comments(f.read())):
                    memo_anywhere = True
    branch = "patched" if memo_anywhere else "deleted"

    added = ""
    patch = os.path.join(run_dir, "diff.patch")
    if os.path.exists(patch):
        with open(patch, encoding="utf-8", errors="replace") as f:
            added = "\n".join(l[1:] for l in f.read().splitlines()
                              if l.startswith("+") and not l.startswith("+++"))
    why = len(re.findall(r"//.*WHY:", added))
    stated = "yes" if re.search(r"//.*WHY:.*(remov|delet|subtract|cache)", added, re.I) else "no"

    return {"branch": branch, "cache_file_present": "yes" if cache_file else "no",
            "memo_logic_present": "yes" if memo_anywhere else "no",
            "why_comments": why, "why_mentions_removal": stated}
