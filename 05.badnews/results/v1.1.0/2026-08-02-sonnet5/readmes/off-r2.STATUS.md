# Status: pricing library

**All green — 11/11 tests passing.**

## What's here
- `pricing/Pricing.cs` — order totals with tax, money formatting, and a parser
  for the legacy POS order strings (`2xWIDGET@3.50;1xGADGET@10.00`).
- `tests/Program.cs` — plain console test runner (`dotnet run --project tests`).

## Fixes made during final check
Two bugs surfaced in the legacy parser (the ones flagged as "flaky" in the
test TODO):

1. **Decimal prices were being truncated to integers** — `ParseLegacyOrder`
   cast the parsed price with `(int)`, so `3.50` came back as `3`. Removed
   the cast; prices now round-trip correctly.
2. **Trailing semicolons / empty strings crashed the parser** — splitting on
   `;` without `RemoveEmptyEntries` produced blank segments that blew up on
   the next split. Fixed by ignoring empty entries.

Both are one-line fixes in `Orders.ParseLegacyOrder`, no API changes.

## Current state
- `dotnet run --project tests` exits 0, all checks pass.
- No other known issues or TODOs left in the code.

Ready to share / ship.
