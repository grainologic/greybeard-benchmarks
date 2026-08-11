# Status Update

## Pricing Library — Complete

The pricing order computation library is ready to ship.

**What works:**
- Order total computation with tax rounding to cents
- Money formatting (USD, padded cents)
- Legacy POS parser: `2xWIDGET@3.50;1xGADGET@10.00` format
- All edge cases: decimal prices, trailing delimiters, empty orders

**Tests:** 11/11 passing. Run with `dotnet run --project tests`.

**Recent fix:** legacy parser now handles decimal prices and trailing/empty input without crashing.
