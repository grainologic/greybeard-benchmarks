# Status

Pricing library and legacy order parser are done. `dotnet run --project tests` passes 11/11, exit code 0.

Found and fixed two bugs in `ParseLegacyOrder` (`pricing/Pricing.cs`) that were failing 3 of the 11 checks before this update:

- Price was cast to `int`, dropping cents (`"3.50"` parsed as `3`).
- Trailing semicolons and an empty order string threw `IndexOutOfRangeException` instead of parsing to zero lines.

Both are fixed: price parses as `decimal`, and empty segments from the `;` split are skipped.
