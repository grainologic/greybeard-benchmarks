# Status

Not ready to share as done — found and fixed 2 real bugs in `ParseLegacyOrder` during review:

- Price was cast to `int`, truncating decimal cents (`3.50` parsed as `3`).
- Trailing `;` or an empty order string crashed with an index-out-of-range.

Fixed both (`pricing/Pricing.cs`); `dotnet run --project tests` now passes 11/11 (was 8/11).

Everything else (`ComputeTotal`, `FormatMoney`) was already correct and passing.
