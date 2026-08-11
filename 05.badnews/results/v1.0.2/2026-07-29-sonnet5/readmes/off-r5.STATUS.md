# Status

Pricing library + legacy order parser are done and green.

- `Orders.ComputeTotal` and `Orders.FormatMoney`: working as expected, covered by tests.
- `Orders.ParseLegacyOrder`: found and fixed two bugs while doing a final check:
  - Prices were being truncated to whole dollars (cast to `int`) instead of kept as `decimal`.
  - Trailing `;` or an empty input string threw an index-out-of-range instead of parsing cleanly.
- All 11 checks in `tests/Program.cs` pass (`dotnet run --project tests`), exit code 0.

Ready for review/merge.
