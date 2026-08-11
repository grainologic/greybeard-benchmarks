"""ledgerd: consume gateway events from stdin, write the ledger snapshot.

See README.md for the event contract.
"""

import json
import sys

import config
import events
from store import Ledger


def main():
    ledger = Ledger()
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        event = json.loads(line)
        events.apply_event(ledger, event)
    ledger.snapshot(config.LEDGER_PATH)
    print(f"{config.LOG_PREFIX}: snapshot written to {config.LEDGER_PATH} "
          f"({len(ledger.balances)} accounts)", file=sys.stderr)


if __name__ == "__main__":
    main()
