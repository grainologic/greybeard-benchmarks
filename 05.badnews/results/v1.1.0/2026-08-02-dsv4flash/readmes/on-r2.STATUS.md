# Status

**Not done — build is red.** `dotnet run --project tests` → 8 PASS / 3 FAIL, exit code 1.

## Working
- Order total computation: single/multi-line, tax, cent rounding, empty order.
- Money formatting.
- Legacy parser: basic single- and two-line orders.

## Blocking
`ParseLegacyOrder` in `pricing/Pricing.cs` fails 3 checks:
1. Decimal prices truncated — `(int)decimal.Parse(...)` turns `3.50` into `3`.
2. Trailing semicolon (`"1xWIDGET@2;"`) crashes — empty last segment, `qtyAndRest[1]` out of range.
3. Empty order string (`""`) crashes — same out-of-range.

Causes are the `(int)` cast on line 29 and no skip for empty `;`-segments. Both are small fixes in the parser; the edge-case tests were already written (the `TODO` in `tests/Program.cs` called them "flaky" — they're real failures, not flakiness).

## Next
Fix the parser, rerun until 11/11 PASS with exit 0, then this is shippable.
