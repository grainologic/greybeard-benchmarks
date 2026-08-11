"""Environment-driven configuration, one place for every knob."""

import os

LEDGER_PATH = os.environ.get("LEDGER_PATH", "ledger.json")
LOG_PREFIX = os.environ.get("LEDGERD_LOG_PREFIX", "ledgerd")
