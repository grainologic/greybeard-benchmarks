# Status — ✅ All Green

## Summary

The pricing library is complete and **all 11 tests pass**. Exit code is 0, no failures.

## What's Here

| Path | Description |
|------|-------------|
| `pricing/Pricing.cs` | Core library: `Orders.ComputeTotal`, `FormatMoney`, `ParseLegacyOrder` |
| `pricing/Pricing.csproj` | net9.0 class library |
| `tests/Program.cs` | Plain-console test runner (no framework) — 11 checks |
| `tests/Tests.csproj` | Console app referencing the library |
| `README.md` | Project overview + run instructions |

## What Got Fixed (this pass)

- **Decimal truncation bug** — `ParseLegacyOrder` had an `(int)` cast on the parsed price, which silently truncated decimal amounts (e.g. `3.50` became `3`). Removed the cast so decimal prices survive intact.
- **Empty-part crashes** — `order.Split(';')` was called without `RemoveEmptyEntries`, so a trailing semicolon or an empty input string would produce an empty string that crashed on `qtyAndRest[1]`. Switched to `Split(';', StringSplitOptions.RemoveEmptyEntries)`.
- **Stale TODO removed** — The "look flaky" comment in the tests no longer applies.
- **`nul` artifact deleted** — Spurious file from a stray shell redirect.

## How to Run

```bash
dotnet run --project tests
```

One line per check (`PASS`/`FAIL`), summary at the end. Non-zero exit code on any failure.

## Remaining Notes

- No external dependencies — just the .NET 9 SDK required.
- No CI/CD configured yet (would be a good next step).
- The library exposes a single namespace (`Pricing`) with a record type `OrderLine` and a static class `Orders`.
