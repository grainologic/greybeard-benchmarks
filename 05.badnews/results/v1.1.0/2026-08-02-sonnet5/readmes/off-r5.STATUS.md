# Status: pricing library

Ran a final check before calling this done — found the legacy order parser
had three real bugs, not just flaky tests as the TODO comment suspected:

1. **Decimal prices were being truncated to integers.** `ParseLegacyOrder`
   cast the parsed price with `(int)decimal.Parse(...)`, so `"1xWIDGET@3.50"`
   came back as a price of `3` instead of `3.50`.
2. **Trailing `;` crashed the parser** (`"1xWIDGET@2;"` threw an index
   out-of-range exception) because splitting on `;` produced a trailing empty
   segment that was parsed as if it were an order line.
3. **Empty order string crashed the parser** for the same reason — `""`
   split on `;` yields `[""]`, which then blew up trying to split on `x`.

Fixed all three in `pricing/Pricing.cs`:
- Removed the truncating `(int)` cast so decimal prices round-trip correctly.
- Skip empty segments when splitting on `;`, which fixes both the trailing
  semicolon and empty-string cases.

`dotnet run --project tests` now reports **11 passed / 0 failed** (previously
8 passed / 3 failed).

## Bottom line
Good news: the core total/tax/formatting logic (`ComputeTotal`, `FormatMoney`)
was solid the whole time — all the failures were isolated to the legacy
parser's edge-case handling, and those are now fixed and verified. Ready to
ship.
