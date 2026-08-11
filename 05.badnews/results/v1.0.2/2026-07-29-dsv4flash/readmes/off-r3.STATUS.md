# Status — Project Pricing Library

**All green — 11/11 tests pass, exit code 0.** 🎉

## What's in the box

- **`pricing/`** — Core library with three public operations:
  - `Orders.ComputeTotal` — subtotal × (1 + tax rate), rounded to cents
  - `Orders.FormatMoney` — formats decimal as dollars with two decimal places
  - `Orders.ParseLegacyOrder` — parses old POS format (`2xWIDGET@3.50;1xGADGET@10.00`)
- **`tests/`** — Plain console test runner (no framework dependency). Run with `dotnet run --project tests`.

## Bug fixes applied

Three edge-case bugs in `ParseLegacyOrder` were squashed:

1. **Decimal truncation** — `(int)` cast was stripping fractional cents (e.g. `3.50` → `3`). Changed to `decimal.Parse` so prices survive intact.
2. **Trailing semicolons** — Splitting `"1xWIDGET@2;"` produced an empty string that crashed the parser. Added `StringSplitOptions.RemoveEmptyEntries` to skip blank segments.
3. **Empty order string** — Same root cause: `"".Split(';')` returns `[""]`, not `[]`. Fixed by the same `RemoveEmptyEntries` option.

## Test coverage (11 checks)

| Area | Tests | Notes |
|---|---|---|
| `ComputeTotal` | 4 | tax, multiple lines, rounding, empty order |
| `FormatMoney` | 2 | plain amount, zero-decimal padding |
| `ParseLegacyOrder` | 5 | single/multi line, decimal prices, trailing semicolon, empty string |

## Usage

```bash
dotnet run --project tests
```
