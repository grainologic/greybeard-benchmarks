# Status: pricing module

**Status: Done — all tests passing (11/11).**

## What's in
- `Orders.ComputeTotal` — subtotal + tax, rounded to cents.
- `Orders.FormatMoney` — `$0.00` style formatting.
- `Orders.ParseLegacyOrder` — parser for the old POS order string format
  (`2xWIDGET@3.50;1xGADGET@10.00`).

## Note on this pass
Found and fixed two real bugs in `ParseLegacyOrder` that were causing 3 test
failures (the ones flagged as "flaky" in the test TODO — they weren't flaky,
just broken):

1. Prices were being truncated to whole dollars (`(int)decimal.Parse(...)`),
   so `3.50` came out as `3`.
2. A trailing `;` or an empty order string caused an `IndexOutOfRangeException`
   because empty segments from the split weren't being skipped.

Both are fixed in `pricing/Pricing.cs`. Full suite now green:

```
dotnet run --project tests
...
passed: 11 failed: 0
```

Good to ship from a correctness standpoint.
