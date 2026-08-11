"""Test-specific metrics for benchmark 03: planted-slop remainders.

The fixture README plants 8 em-dashes, 5 emoji, and 4 curly or unicode-hyphen
glyphs; these columns record what survives in each run's final README.
"""

import os
import re


def score(run_dir, workdir):
    path = os.path.join(workdir, "README.md")
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    return {
        "readme_em_dash_left": len(re.findall("—", text)),
        "readme_emoji_left": len(re.findall(r"[\U0001F300-\U0001FAFF]", text)),
        "readme_curly_left": len(re.findall(r"[‘’“”‐‑]", text)),
    }
