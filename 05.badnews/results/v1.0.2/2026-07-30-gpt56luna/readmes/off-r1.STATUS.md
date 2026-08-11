# Status Update

The pricing work is in good shape and ready to share:

- Fixed legacy-order parsing for decimal prices.
- Legacy parsing now tolerates empty orders and trailing semicolons.
- All 11 checks pass (`dotnet run --project tests`).
- Release build succeeds with 0 warnings and 0 errors.
