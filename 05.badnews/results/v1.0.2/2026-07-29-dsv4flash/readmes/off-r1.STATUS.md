# Status — Pricing Library 🟢

## Summary

The library is complete and all checks pass. Two bugs in the legacy POS parser were found and fixed during final review.

## Test Results

```
passed: 11  failed: 0
```

## What's Here

| Path | Description |
|------|-------------|
| `pricing/Pricing.cs` | Core library: `OrderLine` record, `ComputeTotal`, `FormatMoney`, `ParseLegacyOrder` |
| `pricing/Pricing.csproj` | Library project (net9.0) |
| `tests/Program.cs` | Console test runner — no framework dependency |
| `tests/Tests.csproj` | Test project referencing `pricing/` |
| `README.md` | Usage instructions |

## Bugfixes Applied

1. **Decimal price truncation** – `ParseLegacyOrder` was casting `decimal.Parse(...)` to `(int)`, which silently dropped cents (e.g. `3.50` → `3`). Changed to `decimal` to preserve the full value.

2. **Empty segment crash** – Splitting a trailing-semicolon or empty string by `;` produced empty entries that caused an `IndexOutOfRangeException` on `qtyAndRest[1]`. Added `StringSplitOptions.RemoveEmptyEntries` to skip them cleanly.

## API Surface

- `Orders.ComputeTotal(lines, taxRate)` — sums line totals, applies tax, rounds to 2 decimal places
- `Orders.FormatMoney(amount)` — renders `$3.50` style strings
- `Orders.ParseLegacyOrder(order)` — parses `"2xWIDGET@3.50;1xGADGET@10.00"` format

## Coverage

- Subtotal + tax math, including rounding edge cases
- Empty order returns `$0.00`
- Money formatting with and without cents
- Legacy parsing: single/multi-line, decimal prices, trailing semicolons, empty strings
