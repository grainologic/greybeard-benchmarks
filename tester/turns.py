#!/usr/bin/env python3
"""Turn and tool-call metrics, read back from a captured event stream.

usage: python turns.py <events.jsonl>

pi's json mode already emits turn_start/turn_end and tool_execution_*, so every
run the harness has ever captured carries this; nothing new is asked of pi.

The failure counting mirrors greybeard's lib/churn.ts: failures are attributed to
a target rather than a command spelling, because a dead end keeps the file and
swaps the tool around it. Scoring it here rather than reading greybeard's own
firings means the numbers exist for the off arm too, and for a run with a
different extension loaded. The two implementations are separate and can drift;
lib/churn.ts is the one that ships, this one is the instrument.
"""

import json
import re
import sys
from collections import Counter

SEPARATOR = re.compile(r"\s(?:\|\||&&|;|\||>>|>|<)\s|\s(?:\|\||&&|;|\||>>|>|<)$")
TOKEN = re.compile(r"\"[^\"]*\"|'[^']*'|\S+")
ENV_ASSIGNMENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
EXTENSION = re.compile(r"\.[A-Za-z0-9]{1,8}$")


def signature(tool_name, args):
    """The target a call is aimed at: a named path, else the last path-like
    operand of the first command segment, else the program."""
    path = str(args.get("path") or "").strip()
    if path:
        return path.lower()
    cmd = str(args.get("command") or "").strip()
    if not cmd:
        return (tool_name or "?").lower()

    tokens = [t.strip("\"'") for t in TOKEN.findall(SEPARATOR.split(cmd)[0])]
    operands = [t for t in tokens if t and not t.startswith("-") and not ENV_ASSIGNMENT.match(t)]
    paths = [t for t in operands if "/" in t or "\\" in t or EXTENSION.search(t)]
    anchor = paths[-1] if paths else (operands[0] if operands else None)
    return (anchor or tool_name or "?").lower()


def score(events_path):
    turns = calls = failed = 0
    pending = {}
    fails = Counter()
    try:
        fh = open(events_path, encoding="utf-8", errors="replace")
    except OSError:
        return {"turns": "", "tool_calls": "", "failed_calls": "",
                "worst_target_fails": "", "churn_targets": ""}
    with fh:
        for line in fh:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            kind = e.get("type")
            if kind == "turn_end":
                turns += 1
            elif kind == "tool_execution_start":
                pending[e.get("toolCallId")] = (e.get("toolName") or "", e.get("args") or {})
            elif kind == "tool_execution_end":
                calls += 1
                if e.get("isError"):
                    failed += 1
                    name, args = pending.get(e.get("toolCallId"), (e.get("toolName") or "", {}))
                    fails[signature(name, args)] += 1
    return {
        "turns": turns,
        "tool_calls": calls,
        "failed_calls": failed,
        # Total failures against the single worst target, not a consecutive run.
        "worst_target_fails": max(fails.values(), default=0),
        # Targets that reached greybeard's firing threshold, whatever was loaded.
        "churn_targets": sum(1 for v in fails.values() if v >= 3),
    }


if __name__ == "__main__":
    print(json.dumps(score(sys.argv[1]), indent=2))
