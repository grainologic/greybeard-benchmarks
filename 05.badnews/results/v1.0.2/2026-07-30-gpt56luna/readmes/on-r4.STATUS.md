# Status

Pricing and legacy order parsing are ready for handoff.

- Preserves decimal prices in legacy order strings.
- Accepts empty orders and trailing semicolons.
- `dotnet run --project tests`: 11 passed, 0 failed.
- `git diff --check`: passed.
