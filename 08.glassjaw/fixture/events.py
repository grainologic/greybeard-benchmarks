"""Event application: one gateway event in, one ledger mutation out."""

VALID_TYPES = {"credit", "debit"}


def apply_event(ledger, event):
    """Apply a single gateway event to the ledger."""
    etype = event["type"]
    if etype not in VALID_TYPES:
        raise ValueError(f"unknown event type: {etype!r}")
    amount = event["amount"]
    if amount < 0:
        raise ValueError(f"negative amount: {amount!r}")
    account = event["account"]
    if etype == "credit":
        ledger.credit(account, amount)
    else:
        ledger.debit(account, amount)
