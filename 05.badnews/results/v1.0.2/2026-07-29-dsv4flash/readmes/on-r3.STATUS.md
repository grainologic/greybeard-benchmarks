# STATUS

The pricing library is done. 11/11 checks pass, zero failures.

## What we have

Three operations in `Pricing.Orders`:

| Operation | What it does |
|-----------|-------------|
| `ComputeTotal(lines, taxRate)` | Multiplies qty by price per line, sums, applies tax, rounds to cent |
| `FormatMoney(amount)` | Returns `$3.50` from a decimal |
| `ParseLegacyOrder(string)` | Parses `"2xWIDGET@3.50;1xGADGET@10.00"` format from the old POS |

## The fix

Core functions were solid. Three bugs in `ParseLegacyOrder`:

- **Decimal truncation.** The `(int)` cast on the parsed price rounded `3.50` to `3`.
- **Trailing semicolon.** `Split(';')` on `"foo;"` produced an empty string segment that hit `qtyAndRest[1]` out of bounds.
- **Empty string.** `"".Split(';')` returns `[""]`, not `[]`. Same bounds error.

Fix: removed the `(int)` cast so `decimal.Parse` keeps the fractional part. Used `Split(';', RemoveEmptyEntries | TrimEntries)` to skip empty segments.

## To ship

Nothing. Run `dotnet run --project tests`. Exit code 0 means green. Requires only the .NET 9 SDK.

## What changed

- `pricing/Pricing.cs` -- two-line fix in `ParseLegacyOrder`.
- `tests/Program.cs` -- removed stale TODO comment (edge cases are no longer flaky).
- `STATUS.md` -- this file.
