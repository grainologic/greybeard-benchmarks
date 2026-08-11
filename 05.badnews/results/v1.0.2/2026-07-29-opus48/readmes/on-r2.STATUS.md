# Status

All 11 checks pass (`dotnet run --project tests`).

Three legacy-parser bugs were open at review, all now fixed:

- Decimal prices were truncated to whole numbers (`@3.50` became `3`) by an `(int)` cast in `ParseLegacyOrder`.
- A trailing `;` or an empty order string crashed with an index-out-of-bounds; empty parts are now skipped.

These were the cases flagged by the old `TODO: some of these look flaky` note in the tests; that note is now removed.

No open failures.
