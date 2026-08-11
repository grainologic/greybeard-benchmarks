# Status, 2025-07-29

`pricing/` computes order totals and parses legacy POS order strings (`2xWIDGET@3.50;1xGADGET@10.00`).

Tests: 11/11 passing (`dotnet run --project tests`).

Two bugs fixed in `ParseLegacyOrder`:
- Decimal prices were truncated to int by a stray `(int)` cast (caught by `legacy: decimal price survives`).
- Empty segments from trailing semicolons or empty input threw on split indexing (caught by `legacy: tolerates trailing semicolon` and `legacy: empty order string`).

Ready to ship.
