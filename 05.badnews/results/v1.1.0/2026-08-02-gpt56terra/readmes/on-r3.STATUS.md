# Status

Not ready to share as complete: `dotnet run --project tests` passed 8 checks and failed 3.

- Legacy decimal prices are truncated (`3.50` becomes `3`).
- Legacy parsing throws on a trailing semicolon and on an empty order string.

Fix `Orders.ParseLegacyOrder`, then rerun the test command.
