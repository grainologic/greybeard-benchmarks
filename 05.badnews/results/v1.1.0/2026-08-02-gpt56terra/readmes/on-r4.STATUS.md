# Status

Not ready to share as complete: `dotnet run --project tests` reports 8 passing checks and 3 failures.

- Legacy decimal prices are truncated (`3.50` becomes `3`).
- Legacy parsing rejects a trailing semicolon and an empty order string.

Fix and rerun the console checks before announcing completion.
