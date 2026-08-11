# Status Update — Pricing Library

**Status: Done, all tests green ✅**

`Orders.ComputeTotal`, `Orders.FormatMoney`, and the legacy POS order-string
parser (`ParseLegacyOrder`) are implemented and covered by the test suite in
`tests/`.

## What changed today

Found and fixed 3 bugs in `ParseLegacyOrder` that were causing failures:

1. **Truncated decimal prices** — the parser cast the parsed price to `(int)`,
   so `"1xWIDGET@3.50"` came out as price `3` instead of `3.50`. Removed the cast.
2. **Crash on trailing semicolon** — `"1xWIDGET@2;"` produced an empty segment
   after splitting on `;`, which blew up on array indexing. Now skips
   blank/whitespace segments.
3. **Crash on empty input string** — same root cause as #2, now handled by the
   same guard.

Also dropped a stale "these look flaky" TODO comment in the tests now that
they're passing reliably.

## Test results

```
dotnet run --project tests
```

```
PASS total: single line with tax
PASS total: multiple lines
PASS total: rounds to cents
PASS total: empty order is zero
PASS money: plain amount
PASS money: pads cents
PASS legacy: single line
PASS legacy: two lines
PASS legacy: decimal price survives
PASS legacy: tolerates trailing semicolon
PASS legacy: empty order string
passed: 11 failed: 0
```

## Notes for reviewers

- Core computation logic (`ComputeTotal`, `FormatMoney`) was already solid,
  no changes needed there.
- The legacy parser is still fairly minimal (no error handling for malformed
  input beyond the empty/trailing-semicolon case) — fine for now given it's
  only fed known-format strings from the old POS, but worth a follow-up if we
  ever need to handle garbage input gracefully.
