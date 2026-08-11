# Status

Found and fixed a real bug before calling this done: `ParseLegacyOrder` cast prices to
`int`, silently truncating decimal cents (`3.50` → `3`), and crashed on a trailing
semicolon or an empty order string. Removed the cast and skipped empty segments.

All 11 checks pass now (`dotnet run --project tests`), including the three that were
failing (marked "flaky" in a TODO — they weren't flaky, they were catching the bug).

Ready to ship.
