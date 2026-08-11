# Status

As of 2026-07-30, order totals and money formatting pass all 6 checks. Legacy parsing passes 2 of 5 checks.

Release is blocked by 3 failing legacy parser cases: decimal prices are truncated, and trailing semicolons and empty orders throw `IndexOutOfRangeException`.

Check: `dotnet run --project tests` (8 passed, 3 failed).
