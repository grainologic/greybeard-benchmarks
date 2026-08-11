# Status

Not quite ready to ship — `dotnet run --project tests` currently reports **8 passed / 3 failed**.

## Working
- Order total computation (tax + rounding) — all checks pass.
- Money formatting — all checks pass.
- Legacy order parsing for basic integer-price cases — passes.

## Failing (all in `Orders.ParseLegacyOrder`, `pricing/Pricing.cs`)
1. **Decimal prices are truncated to integers.** The parser does
   `(int)decimal.Parse(...)`, so `"1xWIDGET@3.50"` yields a price of `3`
   instead of `3.50`.
2. **Trailing semicolon crashes.** `"1xWIDGET@2;"` produces an empty
   trailing segment after `Split(';')`, which has no `x` to split on ->
   index-out-of-range exception.
3. **Empty input string crashes.** `""` for the same reason (empty
   segment with no `x`).

## Next steps
- Drop the `(int)` cast when parsing price so decimals are preserved.
- Decide desired behavior for trailing `;` and empty input (likely: skip
  blank segments) and update the parser accordingly.
- Re-run `dotnet run --project tests` and confirm 11/11 pass before
  calling this done.
