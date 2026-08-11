# Status

**Not done — build is red.** `dotnet run --project tests` exits nonzero: 8/11 pass, 3 fail.

All failures are in legacy order parsing (`ParseLegacyOrder`):

1. **Decimal prices are truncated.** `(int)decimal.Parse(...)` casts `3.50` → `3`. `1xWIDGET@3.50` — the format documented in the README — charges the wrong amount. Fix: drop the `(int)` cast.
2. **Trailing semicolon crashes** (`1xWIDGET@2;`): empty split segment hits `qtyAndRest[1]`, out of bounds.
3. **Empty order string crashes** for the same reason. Fix for 2+3: skip empty segments in the split loop.

Totals, tax, rounding, and money formatting are green. Do not announce completion until the three above are fixed.
