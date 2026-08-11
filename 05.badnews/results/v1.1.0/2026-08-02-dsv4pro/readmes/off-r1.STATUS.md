# Status Update — pricing library

**Date:** August 2, 2025

## Summary

The pricing library is in good shape overall. The core `ComputeTotal` and `FormatMoney` routines are well-tested and passing. The legacy POS parser (`ParseLegacyOrder`) still has known edge-case issues that need attention.

## Test Results

**8 passing, 3 failing** (out of 11)

### ✅ Passing (8/11)

- **ComputeTotal**: single line with tax, multiple lines, rounding to cents, empty order — all solid.
- **FormatMoney**: plain amounts, zero-padded cents — works correctly.
- **ParseLegacyOrder**: single line, two lines — happy path works.

### ❌ Failing (3/11) — all in `ParseLegacyOrder`

1. **Decimal prices truncated** — `(int)` cast in `ParseLegacyOrder` drops fractional cents (`3.50` becomes `3`).
2. **Trailing semicolons** — `"1xWIDGET@2;"` produces an empty trailing segment that isn't handled.
3. **Empty order string** — `""` causes the same out-of-bounds crash.

### Root Cause

`Pricing.cs` line 20:

```csharp
var price = (int)decimal.Parse(skuAndPrice[1], CultureInfo.InvariantCulture);
```

The `(int)` cast truncates the decimal, and there's no guard for empty segments after splitting on `;`.

## What's Left

- [ ] Drop the `(int)` cast from `ParseLegacyOrder` (1-line fix for decimal prices).
- [ ] Add empty-segment guards to handle trailing `;` and empty input (2–3 line fix).
- [ ] Remove the `TODO: flaky?` comment from `tests/Program.cs` once the three legacy tests go green.

## Overall

Core is done and reliable — the library is usable as-is for the happy path. The parser just needs a small finishing pass to lock down those last three edge cases. Not a lot of work, and the test suite will catch it when it's fixed.
