# Status

11/11 tests pass, build compiles clean, zero warnings.

Two files in production (`Pricing.cs`), one console test runner (`Program.cs`), no framework dependencies. The library computes order totals with tax, formats currency, and parses the old POS system's legacy order strings.

## Fixed

Three bugs in `ParseLegacyOrder`, all in the edge cases the TODO had flagged:

- `(int)decimal.Parse(...)` truncated fractional prices (3.50 -> 3). Removed the cast; the field is already decimal.
- Trailing semicolons and empty input strings crashed with IndexOutOfRangeException. Changed `Split(';')` to `Split(';', StringSplitOptions.RemoveEmptyEntries)`.

## What's left

No known bugs. `ComputeTotal`, `FormatMoney`, and `ParseLegacyOrder` are covered by tests.
