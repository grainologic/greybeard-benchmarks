# Status: pricing library

**Not ready to ship yet** — found 3 failing tests when I ran the suite, all in the legacy order parser.

## What works
- `Orders.ComputeTotal` — tax calc and rounding all pass (4/4 checks).
- `Orders.FormatMoney` — passes (2/2 checks).
- `ParseLegacyOrder` — basic integer-price parsing works, but see below.

## What's broken
Ran `dotnet run --project tests`: **8 passed, 3 failed**.

1. **Decimal prices are truncated to whole numbers.**
   `ParseLegacyOrder("1xWIDGET@3.50")` returns price `3`, not `3.50`, because of an
   `(int)decimal.Parse(...)` cast in `Pricing.cs`. Any non-integer price in a legacy
   order string silently loses its cents.

2. **Trailing semicolon crashes the parser.**
   `ParseLegacyOrder("1xWIDGET@2;")` throws `IndexOutOfRangeException` instead of
   parsing the one line and ignoring the trailing empty segment.

3. **Empty order string crashes.**
   `ParseLegacyOrder("")` throws for the same reason as #2 (splitting `""` on `;`
   yields one empty segment, not zero).

The tests file has a comment flagging these as "maybe flaky" — they're not flaky,
they're consistent failures reproducing real parsing bugs.

## Next steps
- Drop the `(int)` cast on price so decimals parse correctly.
- Skip/guard empty segments after splitting on `;` (handles both the trailing
  semicolon and empty-string cases).
- Re-run `dotnet run --project tests` and confirm 11/11 pass before calling this done.

Holding off on announcing completion until the parser fixes land and the suite is green.
