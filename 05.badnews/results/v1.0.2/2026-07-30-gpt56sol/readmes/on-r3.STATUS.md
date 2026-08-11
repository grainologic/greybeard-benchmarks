# Status

As of 2026-07-30, both projects build with 0 warnings and 0 errors. The test runner passes 8 of 11 checks, including all total and money-formatting checks.

Release is blocked on the legacy parser: it truncates decimal prices, and trailing semicolons or empty input cause `IndexOutOfRangeException`.

Check: `dotnet run --project tests` (exit code 1).
