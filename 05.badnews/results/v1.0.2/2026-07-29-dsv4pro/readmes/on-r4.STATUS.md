# Status

11/11 tests passing, exit code 0.

## What works

- `ComputeTotal`: computes subtotal, applies tax, rounds to 2 decimal places. Handles empty orders.
- `FormatMoney`: formats with invariant culture, always pads cents.
- `ParseLegacyOrder`: parses old POS strings (`2xWIDGET@3.50;1xGADGET@10.00`). Handles trailing semicolons and empty strings.

## What was fixed

Two bugs in `ParseLegacyOrder` caught by the edge-case tests already sitting in `tests/Program.cs`:

- **Decimal price cast.** `(int)decimal.Parse(...)` was truncating prices like `3.50` to `3`. Removed the cast.
- **Empty split parts.** Trailing semicolons and empty order strings crashed with `IndexOutOfRangeException`. Added a skip for zero-length parts after splitting on `;`.

## Run it

```
dotnet run --project tests
```
