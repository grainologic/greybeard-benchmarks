# Status

All checks pass: `dotnet run --project tests` → 11/11, exit 0.

This round:
- Fixed legacy order parsing. Prices were truncated to whole dollars by an `int` cast (`1xWIDGET@3.50` → `$3`); they now stay decimals.
- Empty order strings and trailing semicolons crashed the parser with `IndexOutOfRangeException`; empty segments are now skipped.

The three previously failing checks (`decimal price survives`, `tolerates trailing semicolon`, `empty order string`) now pass. No known outstanding issues.
