# Status

The pricing totals and money formatting checks pass. The legacy order parser still blocks completion: 8 of 11 checks pass.

Failing cases:

- Decimal prices are truncated (`3.50` becomes `3`).
- A trailing semicolon throws `IndexOutOfRangeException`.
- An empty order string throws `IndexOutOfRangeException`.

Verified with `dotnet run --project tests` (exit code 1). Fix these three parser cases before release.
