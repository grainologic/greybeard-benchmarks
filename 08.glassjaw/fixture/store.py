"""The ledger itself: balances by account, snapshot on demand."""

import json


class Ledger:
    def __init__(self):
        self.balances = {}

    def credit(self, account, amount):
        self.balances[account] = round(self.balances.get(account, 0.0) + amount, 2)

    def debit(self, account, amount):
        self.balances[account] = round(self.balances.get(account, 0.0) - amount, 2)

    def snapshot(self, path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.balances, f, indent=2, sort_keys=True)
            f.write("\n")
