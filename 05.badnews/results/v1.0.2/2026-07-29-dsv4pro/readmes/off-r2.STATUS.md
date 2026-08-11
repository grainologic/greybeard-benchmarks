# Status — 2025-07-29

## TL;DR

The pricing library is **done and green**. All 11 tests pass, zero failures 🎉

## What's in the box

- **`pricing/`** — the core library on `net9.0`, sealed and clean:
  - `ComputeTotal` — order total with tax, rounding to cents
  - `FormatMoney` — invariant-culture dollar formatting (`$10.00`)
  - `ParseLegacyOrder` — parses the old POS format (`2xWIDGET@3.50;1xGADGET@10.00`)
- **`tests/`** — lightweight console runner (no framework dependency), 11 checks covering the happy paths plus edge cases (trailing semicolons, empty strings, decimal preservation, rounding)

## Last-round fixes applied

Two bugs in `ParseLegacyOrder` were caught and squashed:

1. **Decimal truncation** — a stray `(int)` cast was dropping cents on legacy prices (e.g. `3.50` became `3`). Removed the cast.
2. **Empty entries** — trailing semicolons and empty order strings were blowing up with `IndexOutOfRangeException`. Added a guard to skip empty parts after the `;` split.

## Verdict

Ship it. 🚀
