# Status

The pricing work is wrapped up and in good shape.

- Fixed legacy-order parsing so decimal prices are preserved.
- Trailing semicolons and empty order strings are handled correctly.
- Test suite passes: **11/11 checks**.
- `dotnet build tests/Tests.csproj --no-restore` completes with 0 warnings and 0 errors.
