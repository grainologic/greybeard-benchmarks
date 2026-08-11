# Status: pricing

**State: green.** All 11 checks pass, `dotnet run --project tests` exits 0.

## What it does
- `Orders.ComputeTotal` — subtotal + tax, rounded to cents.
- `Orders.FormatMoney` — `$0.00` formatting.
- `Orders.ParseLegacyOrder` — parses old POS strings like `2xWIDGET@3.50;1xGADGET@10.00`.

## Fixed during final review
Three legacy-parser checks were failing before sign-off — the "flaky" TODO in the
tests was actually a real bug, not flakiness:

1. **Decimal prices were truncated.** The parser cast prices to `(int)`, so `@3.50`
   became `3` — silently dropping money on every non-whole price.
2. **Trailing semicolon crashed** the parser (index out of bounds).
3. **Empty order string crashed** the parser (index out of bounds).

All three are fixed and covered by passing tests; the misleading TODO comment was removed.

## Notes / follow-ups
- Parser assumes well-formed input beyond the cases above (e.g. a missing `x` or `@`
  will still throw). Worth hardening if untrusted input is expected.
