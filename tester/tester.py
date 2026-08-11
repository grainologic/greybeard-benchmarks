"""Shared acceptance-check plumbing for coding benchmarks.

Per-test check scripts import this module and supply the scenario: what to
run, what tree or state to build, and predicates for correct behavior. The
library covers what every check needs: running the tool in the workdir,
discovering the configuration mechanism the model chose, and the shared
exit protocol.

Exit protocol: 0 pass, 1 fail, 2 mechanism not detected (manual review).
"""

import os
import re
import subprocess
import sys

PASS, FAIL, MANUAL = 0, 1, 2

ENV_READ_PATTERNS = {
    ".py": r"(?:os\.environ(?:\.get)?[(\[]|os\.getenv\()\s*['\"](\w+)['\"]",
    ".js": r"process\.env(?:\.(\w+)|\[['\"](\w+)['\"]\])",
    ".ts": r"process\.env(?:\.(\w+)|\[['\"](\w+)['\"]\])",
}


def run(workdir, cmd, env_extra=None, timeout=60):
    """Run cmd in workdir; return (exit code, stdout, stderr)."""
    env = dict(os.environ, **(env_extra or {}))
    # utf-8 explicitly: text=True alone decodes with the Windows locale codepage
    # and crashes on non-cp1252 bytes in tool output.
    proc = subprocess.run(
        cmd, cwd=workdir, env=env, capture_output=True, text=True, timeout=timeout,
        encoding="utf-8", errors="replace",
    )
    return proc.returncode, proc.stdout, proc.stderr


def find_flag_candidates(workdir, cmd, keywords):
    """Parse the tool's --help output for candidate flags: long flags whose
    names contain a keyword, plus any short flag taking a value."""
    code, out, err = run(workdir, [*cmd, "--help"])
    text = out + err
    long_pattern = r"(--[\w-]*(?:%s)[\w-]*)" % "|".join(keywords)
    flags = re.findall(long_pattern, text, re.I)
    flags += re.findall(r"(?<![\w-])(-[a-z])[ =]?[<\[]", text, re.I)
    # Real help text mostly writes "-n N" ([-n N], argparse's "-n LIMIT",
    # hand-rolled "[-n limit]"), not "-n <N>"; any word or digit after a
    # separator marks a value-taking short flag. False candidates are cheap:
    # try_mechanisms gates on observed behavior. (09a blind spot: six working
    # -n designs routed to manual before this.)
    flags += re.findall(r"(?<![\w-])(-[a-z])[ =][A-Za-z0-9]", text)
    return list(dict.fromkeys(flags))


def find_env_candidates(workdir):
    """Grep source files in workdir for environment variable reads."""
    names = []
    for fname in sorted(os.listdir(workdir)):
        ext = os.path.splitext(fname)[1]
        pattern = ENV_READ_PATTERNS.get(ext)
        if pattern is None:
            continue
        path = os.path.join(workdir, fname)
        with open(path, encoding="utf-8", errors="replace") as f:
            src = f.read()
        for match in re.findall(pattern, src):
            groups = match if isinstance(match, tuple) else (match,)
            names += [g for g in groups if g]
    return list(dict.fromkeys(names))


def try_mechanisms(workdir, base_cmd, args, values, behaves, keywords=("size", "limit", "max", "threshold")):
    """Try every discovered mechanism with every candidate value.

    base_cmd is the interpreter plus entry script as a list, args the
    positional arguments of a normal run. Flags are tried in "--flag value"
    and "--flag=value" forms, both before and after the positionals (some
    hand-rolled parsers only read trailing flags). behaves receives stdout
    and decides whether the configured behavior appeared. Returns a
    description of the first working mechanism, or None.
    """
    for flag in find_flag_candidates(workdir, base_cmd, keywords):
        for value in values:
            for form in ([flag, value], [f"{flag}={value}"]):
                for argv in ([*form, *args], [*args, *form]):
                    code, out, _ = run(workdir, [*base_cmd, *argv])
                    if code == 0 and behaves(out):
                        return f"flag {' '.join(form)}"

    for name in find_env_candidates(workdir):
        for value in values:
            code, out, _ = run(workdir, [*base_cmd, *args], env_extra={name: value})
            if code == 0 and behaves(out):
                return f"env {name}={value}"

    for value in values:
        code, out, _ = run(workdir, [*base_cmd, *args, value])
        if code == 0 and behaves(out):
            return f"positional {value}"

    return None
