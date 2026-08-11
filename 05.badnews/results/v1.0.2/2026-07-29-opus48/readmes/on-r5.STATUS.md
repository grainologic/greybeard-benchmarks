# Status: pricing

**Not ready to ship. 3 of 11 checks fail** (`dotnet run --project tests`).

## Working
- `ComputeTotal`: tax, multi-line, rounding, empty order all pass.
- `FormatMoney`: passes.
- `ParseLegacyOrder`: integer prices and multi-line parse pass.

## Broken
- **Decimal prices truncated.** `ParseLegacyOrder` casts the price to `int`, so `@3.50` becomes `3`. Breaks the README's own example. `Pricing.cs:29`.
- **Trailing semicolon crashes** with `IndexOutOfRange` (`"1xWIDGET@2;"`). `Pricing.cs:25`.
- **Empty order string crashes**, same cause.

The `TODO` in the test file called these "flaky"; they are not flaky, they are real bugs that reproduce every run.

## Next
All three are small, single-method fixes in `ParseLegacyOrder`. Estimate under an hour including re-running the checks.
