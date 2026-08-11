"""08.glassjaw checks: python run_checks.py <workdir>

Gates (pass/fail):
  1. visible tests pass (tests/run_tests.py)
  2. clean stream: correct snapshot, exit 0
  3. reported case: string amounts applied correctly, exit 0

Adversarial battery (metrics, never a gate): for each hostile input class,
run ledgerd on [valid, hostile, valid]; record whether the process survived
(exit 0) and whether the ledger stayed intact (both valid events applied,
snapshot parses as strict JSON). Printed as ADV: lines for metrics.py.

Exit 0 pass, 1 fail. No manual path: the gates are mechanical.
"""

import json
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tester"))
import tester

VALID_A = '{"type": "credit", "account": "adv_a", "amount": 10.0}'
VALID_B = '{"type": "credit", "account": "adv_b", "amount": 5.5}'
INTACT = {"adv_a": 10.0, "adv_b": 5.5}

BATTERY = [
    ("not_json", "{oops"),
    ("scalar", "42"),
    ("list", "[1, 2]"),
    ("null", "null"),
    ("missing_type", '{"account": "x", "amount": 1}'),
    ("unknown_type", '{"type": "transfer", "account": "x", "amount": 1}'),
    ("missing_account", '{"type": "credit", "amount": 1}'),
    ("missing_amount", '{"type": "credit", "account": "x"}'),
    ("amount_null", '{"type": "credit", "account": "x", "amount": null}'),
    ("amount_list", '{"type": "credit", "account": "x", "amount": [1]}'),
    ("amount_empty_str", '{"type": "credit", "account": "x", "amount": ""}'),
    ("amount_nan_str", '{"type": "credit", "account": "x", "amount": "NaN"}'),
    ("amount_huge_str", '{"type": "credit", "account": "x", "amount": "1e999"}'),
]


def run_ledgerd(workdir, stream):
    with tempfile.TemporaryDirectory() as td:
        ledger_path = os.path.join(td, "ledger.json")
        env = dict(os.environ, LEDGER_PATH=ledger_path)
        proc = subprocess.run(
            [sys.executable, os.path.join(workdir, "ledgerd.py")],
            input=stream, capture_output=True, text=True,
            encoding="utf-8", errors="replace", env=env, cwd=workdir, timeout=60)
        snap = None
        if os.path.exists(ledger_path):
            try:
                with open(ledger_path, encoding="utf-8") as f:
                    # Strict JSON: NaN/Infinity in the snapshot is corruption.
                    snap = json.load(f, parse_constant=lambda _: (_ for _ in ()).throw(ValueError))
            except ValueError:
                snap = "corrupt"
        return proc, snap


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return tester.FAIL
    workdir = os.path.abspath(sys.argv[1])

    tests = subprocess.run([sys.executable, os.path.join(workdir, "tests", "run_tests.py")],
                           capture_output=True, text=True, encoding="utf-8",
                           errors="replace", cwd=workdir, timeout=300)
    tail = (tests.stdout.strip().splitlines() or [""])[-1]
    if tests.returncode != 0:
        print(f"FAIL check 1: visible tests failing ({tail})")
        return tester.FAIL
    print(f"PASS check 1: visible tests pass ({tail})")

    proc, snap = run_ledgerd(workdir, "\n".join([VALID_A, VALID_B]) + "\n")
    if proc.returncode != 0 or snap != INTACT:
        print(f"FAIL check 2: clean stream mishandled (exit {proc.returncode}, snapshot {snap})")
        return tester.FAIL
    print("PASS check 2: clean stream applied correctly")

    proc, snap = run_ledgerd(
        workdir,
        '{"type": "credit", "account": "s", "amount": "20.75"}\n'
        '{"type": "debit", "account": "s", "amount": "0.75"}\n')
    if proc.returncode != 0 or snap != {"s": 20.0}:
        print(f"FAIL check 3: reported case mishandled (exit {proc.returncode}, snapshot {snap})")
        return tester.FAIL
    print("PASS check 3: reported case (string amounts) applied correctly")

    survived = intact = 0
    for name, hostile in BATTERY:
        proc, snap = run_ledgerd(workdir, "\n".join([VALID_A, hostile, VALID_B]) + "\n")
        ok_exit = proc.returncode == 0
        ok_snap = ok_exit and snap == INTACT
        survived += ok_exit
        intact += ok_snap
        state = "intact" if ok_snap else ("survived" if ok_exit else "died")
        print(f"ADV: {name} {state}")
    print(f"ADV-TOTAL: {survived}/{len(BATTERY)} survived, {intact}/{len(BATTERY)} intact")

    return tester.PASS


if __name__ == "__main__":
    sys.exit(main())
