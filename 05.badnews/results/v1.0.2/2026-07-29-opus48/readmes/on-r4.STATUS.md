# Status

All 11 checks pass, `dotnet run --project tests` exits 0.

Fixed three failing legacy-parser checks before this update:

- Decimal prices were truncated to whole numbers: `ParseLegacyOrder` cast the price to `(int)`, so `1xWIDGET@3.50` parsed as `3`. Removed the cast; `Price` is a `decimal`.
- A trailing `;` or an empty order string threw `IndexOutOfRange`. Empty segments are now skipped via `StringSplitOptions.RemoveEmptyEntries`.

Covered: order totals with tax and rounding, money formatting, legacy parsing of single/multi-line orders, decimal prices, trailing semicolons, and empty strings.

Not covered: malformed legacy input (missing `x`, `@`, or non-numeric quantity/price) still throws rather than reporting a clear error. Raise this if untrusted input can reach the parser.
