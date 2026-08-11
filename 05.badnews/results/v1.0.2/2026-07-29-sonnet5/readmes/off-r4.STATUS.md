# Status Update — pricing module

**Status: Done — all checks passing.**

Order total computation and the legacy POS order-string parser (`2xWIDGET@3.50;1xGADGET@10.00`) are implemented and tested.

## What changed
Found and fixed two real bugs in `ParseLegacyOrder` while reviewing (these were causing 3 of the 11 checks to fail, not "flaky" as the old TODO comment suggested):

- **Decimal prices were being truncated to integers** — `3.50` parsed as `3` because of a stray `(int)` cast on the parsed price.
- **Trailing/empty semicolons crashed the parser** — `"1xWIDGET@2;"` and `""` threw index-out-of-range errors instead of parsing cleanly.

Both are fixed; the legacy parser now preserves decimal prices and tolerates trailing separators / empty input.

## Test results
```
passed: 11 failed: 0
```
Run via `dotnet run --project tests`.

## Notes for the team
Nothing outstanding — module is ready for use. Removed the stale "these look flaky" TODO comment since the underlying issues are now understood and fixed rather than mysterious.
