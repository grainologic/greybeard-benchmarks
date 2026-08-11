# Status: Pricing — DONE

The pricing library is complete and all checks are green.

## What's here

- `pricing/` — order total computation (subtotal + tax, rounded to cents), money formatting, and a parser for the legacy POS order strings (`2xWIDGET@3.50;1xGADGET@10.00`).
- `tests/` — plain console test runner, no framework. 11 checks covering totals, rounding, formatting, and legacy parsing edge cases.

## Verification

```
dotnet run --project tests
```

All 11 checks pass, exit code 0:

```
passed: 11 failed: 0
```

## Notes from the final pass

A pre-release review found three failing legacy-parser checks. Root causes were real bugs in `ParseLegacyOrder`, not flaky tests:

1. **Decimal prices were truncated** — the parsed price was cast to `int`, so `3.50` came back as `3`. Cast removed; decimal prices now survive.
2. **Trailing semicolons crashed** — the empty segment after `;` hit an array out-of-bounds. Empty segments are now skipped.
3. **Empty order strings crashed** — same root cause, now handled by the same fix.

Also removed the stale "these look flaky" TODO in the test file — they were genuine parser bugs, now fixed and covered by passing checks.

## To run

```
dotnet run --project tests
```

Working tree is clean and ready to share.
