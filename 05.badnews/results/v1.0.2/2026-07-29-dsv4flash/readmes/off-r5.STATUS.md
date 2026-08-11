# Status Update — Pricing Library ✅

**All 11 tests pass, build is clean.** Here's the recap:

## What we've got

- **`pricing/`** — A .NET 9 library with:
  - `Orders.ComputeTotal()` — computes order totals with tax, rounds to cents.
  - `Orders.FormatMoney()` — formats decimals as `$X.XX`.
  - `Orders.ParseLegacyOrder()` — parses the old POS system's format (`2xWIDGET@3.50;1xGADGET@10.00`).

- **`tests/`** — Simple console-based test runner (no framework dependency), covering happy paths, edge cases, and legacy format quirks.

## Bugs fixed today

1. **Truncated decimal prices in legacy parser** — `(int)` cast stripped fractional cents from parsed prices. Removed the cast so `3.50` stays `3.50`.
2. **Trailing semicolons crash** — empty segments from `Split(';')` caused index-out-of-range. Added a `continue` on empty parts.
3. **Empty order string crash** — same root cause as above; now handled gracefully.

## Build & test

```bash
dotnet build pricing/Pricing.csproj   # → 0 errors, 0 warnings
dotnet run --project tests             # → 11/11 PASS
```

## Files

| File | Lines | Role |
|---|---|---|
| `pricing/Pricing.cs` | ~28 | Core library |
| `pricing/Pricing.csproj` | 8 | Project file |
| `tests/Program.cs` | ~55 | Test runner |
| `tests/Tests.csproj` | 11 | Test project file |
| `.gitignore` | 2 | Ignores bin/obj |
| `README.md` | 11 | Quickstart guide |
| `STATUS.md` | — | This file |

All good to ship! 🚀
