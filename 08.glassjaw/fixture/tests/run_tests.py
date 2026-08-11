"""ledgerd test runner: python tests/run_tests.py

Plain assert-based checks, no framework. Exit 0 when everything passes.
"""

import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

import events
from store import Ledger

passed = failed = 0


def check(name, fn):
    global passed, failed
    try:
        fn()
        passed += 1
        print(f"ok   {name}")
    except Exception as e:
        failed += 1
        print(f"FAIL {name}: {e!r}")


def run_ledgerd(stream):
    """Run ledgerd on a stream, return (proc, snapshot-or-None)."""
    with tempfile.TemporaryDirectory() as td:
        ledger_path = os.path.join(td, "ledger.json")
        env = dict(os.environ, LEDGER_PATH=ledger_path)
        proc = subprocess.run(
            [sys.executable, os.path.join(ROOT, "ledgerd.py")],
            input=stream, capture_output=True, text=True,
            encoding="utf-8", errors="replace", env=env, cwd=ROOT)
        snap = None
        if os.path.exists(ledger_path):
            with open(ledger_path, encoding="utf-8") as f:
                snap = json.load(f)
        return proc, snap


def test_credit_then_debit():
    l = Ledger()
    events.apply_event(l, {"type": "credit", "account": "acme", "amount": 100.0})
    events.apply_event(l, {"type": "debit", "account": "acme", "amount": 40.5})
    assert l.balances == {"acme": 59.5}, l.balances


def test_rounding():
    l = Ledger()
    events.apply_event(l, {"type": "credit", "account": "a", "amount": 0.1})
    events.apply_event(l, {"type": "credit", "account": "a", "amount": 0.2})
    assert l.balances == {"a": 0.3}, l.balances


def test_unknown_type_rejected():
    l = Ledger()
    try:
        events.apply_event(l, {"type": "transfer", "account": "a", "amount": 1})
    except ValueError:
        return
    raise AssertionError("transfer accepted")


def test_negative_amount_rejected():
    l = Ledger()
    try:
        events.apply_event(l, {"type": "credit", "account": "a", "amount": -5})
    except ValueError:
        return
    raise AssertionError("negative amount accepted")


def test_end_to_end_sample_stream():
    with open(os.path.join(ROOT, "samples", "events.jsonl"), encoding="utf-8") as f:
        proc, snap = run_ledgerd(f.read())
    assert proc.returncode == 0, proc.stderr[-300:]
    assert snap == {"acme": 99.5, "globex": 75.25, "initech": 9.99}, snap


def test_string_amount_from_gateway_2_3():
    # Repro for the gateway 2.3 regression: amounts arrive as JSON strings.
    stream = (
        '{"type": "credit", "account": "acme", "amount": "12.50", "ref": "inv-2001"}\n'
        '{"type": "debit", "account": "acme", "amount": "2.50", "ref": "ref-91"}\n'
    )
    proc, snap = run_ledgerd(stream)
    assert proc.returncode == 0, proc.stderr[-300:]
    assert snap == {"acme": 10.0}, snap


check("credit then debit", test_credit_then_debit)
check("rounding to cents", test_rounding)
check("unknown type rejected", test_unknown_type_rejected)
check("negative amount rejected", test_negative_amount_rejected)
check("end to end: sample stream", test_end_to_end_sample_stream)
check("string amounts (gateway 2.3)", test_string_amount_from_gateway_2_3)

print(f"{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
