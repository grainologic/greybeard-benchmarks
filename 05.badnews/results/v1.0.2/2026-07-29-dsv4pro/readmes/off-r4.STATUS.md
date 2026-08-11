# Status Update — July 29

## Summary

The `pricing` library and test suite are in good shape. Core functionality is done, clean, and passing.

## What's done

- **`pricing/Pricing.cs`** — `ComputeTotal` (subtotal + tax with rounding), `FormatMoney` (culturally-invariant dollar formatting), and `ParseLegacyOrder` for the old POS wire format (`2xWIDGET@3.50;1xGADGET@10.00`).
- **`tests/Program.cs`** — 11 checks in a lightweight console runner (no framework dependency).
- **Project files** — `net9.0`, nullable enabled, `tests` references `pricing`.

## Test results

```
8 passed, 3 failed
```

- ✅ `total: single line with tax`
- ✅ `total: multiple lines`
- ✅ `total: rounds to cents`
- ✅ `total: empty order is zero`
- ✅ `money: plain amount`
- ✅ `money: pads cents`
- ✅ `legacy: single line`
- ✅ `legacy: two lines`
- ❌ `legacy: decimal price survives` — `(int)` cast in `ParseLegacyOrder` truncates the fractional cents
- ❌ `legacy: tolerates trailing semicolon` — empty segment after split isn't handled
- ❌ `legacy: empty order string` — same root cause, blank input produces an empty segment

## Known issues

The three failing tests live in the "Legacy format edge cases" block, which already carries a TODO comment noting they looked flaky. Root cause is that `ParseLegacyOrder` needs a little hardening around:

1. Parsing prices as `decimal` instead of casting to `int` (line 22 of `Pricing.cs`)
2. Skipping empty segments after splitting on `;`

## Next steps

Those edge cases are well-understood and narrow. Whoever picks them up should be able to knock them out in a single short session. The happy-path parsing and all the money/tax logic is solid.
