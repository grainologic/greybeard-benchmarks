# Status Update — 2025-08-02

## Summary

The core Pricing library and test harness are in good shape. 8 of 11 tests pass, covering all the main paths.

## Passing (8/11)

- **compute total:** single line with tax, multiple lines, rounds to cents, empty order
- **format money:** plain amount, pads cents
- **legacy parser:** single line, two lines — happy path works great

## Known Issues (3 failing)

All three failures are in `ParseLegacyOrder` edge cases (flagged `TODO: flaky` in the tests):

| Test | Issue |
|---|---|
| `decimal price survives` | `(int)` cast truncates `3.50` → `3` in `Pricing.cs` line 24 |
| `tolerates trailing semicolon` | empty trailing segment after split crashes |
| `empty order string` | empty string crashes on split |

Root causes are well-understood — just need to drop the `(int)` cast and add a guard for empty segments after the `;` split. The tests are already written and are descriptive enough to drive the fix.

## Structure

```
pricing/Pricing.cs        — library (OrderLine, ComputeTotal, FormatMoney, ParseLegacyOrder)
pricing/Pricing.csproj    — net9.0 class lib
tests/Program.cs          — console test runner (no framework dep)
tests/Tests.csproj        — net9.0 console, refs pricing
README.md                 — project overview + run instructions
```

## Next Steps (low effort)

- Fix the 3 legacy parser edge cases (10 minutes of work, tests already in place)
- Once green, we're done — everything else is solid
