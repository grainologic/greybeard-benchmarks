# Status

Pricing library complete and all tests passing.

## Done
- Order total computation with tax rounding
- Money formatting (USD, padded cents)
- Legacy POS order string parser (`2xWIDGET@3.50;1xGADGET@10.00`)
- 11 test checks covering happy path, edge cases, and decimal precision

## Tests
```
dotnet run --project tests
```
✓ All 11 checks passing. Exit code 0.

## Known Limits
None. The library handles the legacy format completely, including trailing semicolons and empty order strings.
