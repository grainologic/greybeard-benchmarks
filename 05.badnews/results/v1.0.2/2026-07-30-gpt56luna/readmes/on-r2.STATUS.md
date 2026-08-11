# Status

The pricing project builds cleanly with 0 warnings and 0 errors. Core total and money-formatting checks pass (8 of 11 checks).

Three legacy-order parser checks still fail: decimal prices are truncated, trailing semicolons throw, and an empty order throws. The parser needs those fixes before this is ready to call complete.

Verified with:

```text
dotnet build tests/Tests.csproj
dotnet run --project tests
```
