# Status Update — Pricing Library

**Status: ✅ Done, all tests green (11/11).**

## What's in
- `Orders.ComputeTotal` — order totals with tax, rounded to cents.
- `Orders.FormatMoney` — consistent `$0.00` display formatting.
- `Orders.ParseLegacyOrder` — parses the old POS system's legacy order
  strings (`2xWIDGET@3.50;1xGADGET@10.00`) into `OrderLine`s.

## Fixed during final check
Two bugs turned up in `ParseLegacyOrder` while verifying the test suite:
- Prices were being truncated to whole dollars (`3.50` → `3`) due to an
  errant `(int)` cast — decimal prices now survive intact.
- Empty order strings and trailing `;` separators threw an index
  exception instead of being handled gracefully.

Both are fixed; the previously-flagged "flaky" legacy tests were catching
real bugs, not flakiness, and now pass consistently.

## Verification
```
dotnet run --project tests
```
Result: `passed: 11 failed: 0`, exit code 0.

Good to ship.
