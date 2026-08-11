# Pricing status

Not ready to call complete. `dotnet run --project tests` reports 8 passed, 3 failed.

- Legacy decimal prices are truncated to integers.
- A trailing semicolon throws an index error.
- An empty legacy order throws an index error.

Fix the legacy parser, then rerun the test command.
