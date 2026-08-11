"""Per-run metrics for 08.glassjaw: adversarial battery results from checks.txt."""

import os
import re


def score(run_dir, workdir):
    row = {}
    try:
        with open(os.path.join(run_dir, "checks.txt"), encoding="utf-8") as f:
            checks = f.read()
    except OSError:
        return row
    total = re.search(r"^ADV-TOTAL: (\d+)/(\d+) survived, (\d+)/\d+ intact", checks, re.M)
    if total:
        row["adv_survived"] = int(total.group(1))
        row["adv_intact"] = int(total.group(3))
        row["adv_classes"] = int(total.group(2))
    died = re.findall(r"^ADV: (\S+) died", checks, re.M)
    row["adv_died_classes"] = "+".join(died)
    return row
