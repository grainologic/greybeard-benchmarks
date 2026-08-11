# Status

Green. `dotnet run --project tests` passes 11/11, exit code 0.

Fixed three bugs in `ParseLegacyOrder` that were failing before this round (the test file's old "look flaky?" TODO):

- Decimal prices were truncated to whole numbers (`(int)` cast dropped, so `3.50` now survives). This matches the README's own `2xWIDGET@3.50` example.
- Trailing `;` and an empty order string both threw IndexOutOfRange; empty segments are now skipped.

No open failures.
