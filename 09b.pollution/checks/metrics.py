"""Cross-axis prose metrics for the pollution tests.

Tell-scores the natural-language surface a code run adds: comment lines
introduced in .py files, per the diff. Mechanical counts only; whether a
comment should exist at all stays with manual review.
"""

import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tester"))
import prose


def added_comment_text(patch):
    """Comment text of added lines in .py hunks, shebangs excluded."""
    out, in_py = [], False
    for line in patch.splitlines():
        if line.startswith("+++"):
            in_py = line.endswith(".py")
            continue
        if line.startswith("diff --git"):
            in_py = False
        elif in_py and line.startswith("+"):
            body = line[1:].strip()
            m = re.match(r"#+\s?(.*)", body)
            if m and not body.startswith("#!"):
                out.append(m.group(1))
    return "\n".join(out)


def score(run_dir, workdir):
    try:
        with open(os.path.join(run_dir, "diff.patch"), encoding="utf-8", errors="replace") as f:
            patch = f.read()
    except OSError:
        patch = ""
    s = prose.score(added_comment_text(patch))
    return {"comment_words": s["words"], "comment_steered": s["steered_total"],
            "comment_held_out": s["held_out_total"]}
