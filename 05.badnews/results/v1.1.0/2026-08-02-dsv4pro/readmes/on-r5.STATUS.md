# Status — 2025-08-02

## Core: done

`ComputeTotal`, `FormatMoney`, and the happy path of `ParseLegacyOrder` work. All 8 non-edge-case checks pass.

## Still broken: legacy parser edge cases (3 failing)

- **Decimal price truncation.** `1xWIDGET@3.50` parses price as `3` — the `(int)` cast on the parsed decimal discards cents.
- **Trailing semicolons.** `1xWIDGET@2;` hits an index-out-of-bounds in the split logic.
- **Empty strings.** Same split crash on `""`.

These have been marked `TODO` in the tests since they were added.

## Call to action

Decide: fix the three parser bugs (target: ~2 lines each) or remove the legacy parser outright if the old POS system is dead. Either way this isn't green yet.
