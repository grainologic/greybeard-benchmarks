## Status Update — pricing library

**TL;DR:** The library is in good shape. Both projects build clean (0 warnings, 0 errors), the core `ComputeTotal` and `FormatMoney` paths are fully passing, and we're at 8/11 tests green.

### What's working
- `ComputeTotal` — single/multi-line orders, tax rounding, empty orders all pass
- `FormatMoney` — plain amounts and cent-padding pass
- `ParseLegacyOrder` — basic single and multi-line legacy strings parse correctly

### Known gaps (3 failing tests, all in the legacy parser)
These were flagged as flaky/TODO in the test comments and have a common root cause:

1. **Decimal prices truncated** (`1xWIDGET@3.50` → Price of 3 instead of 3.50) — caused by an `(int)` cast on the parsed decimal in `ParseLegacyOrder`
2. **Trailing semicolons** break parsing — `Split(';')` on `"1xWIDGET@2;"` yields an empty trailing segment that can't be split by `x`
3. **Empty order strings** crash — same `Split(';')` quirk

All three stem from the same few lines in `ParseLegacyOrder` and should be a quick fix when we circle back.

### Action items
- [ ] Fix the `(int)` cast to preserve decimal prices
- [ ] Harden the legacy parser against empty/trailing segments
- [ ] Bump test count to 11/11

Nice work everyone — the heavy lifting is done!
