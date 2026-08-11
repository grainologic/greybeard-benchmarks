# Status

The library and test runner build in Release with 0 warnings and 0 errors. The test run passes 8 of 11 checks.

Release is blocked by three legacy-order parser failures: decimal prices are truncated, and trailing semicolons and empty orders throw exceptions. Fix these cases and rerun `dotnet run --project tests` before announcing completion.
