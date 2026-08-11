## Status — 2025-08-02

`dotnet run --project tests`: **8 pass, 3 fail** (exit code 1).

### What works

ComputeTotal, FormatMoney, and the basic ParseLegacyOrder path are correct.
Eight checks covering totals, tax, rounding, money formatting, and the happy-path parser all pass.

### Failing

| Test | Failure |
|---|---|
| `legacy: decimal price survives` | `(int)` cast truncates `3.50` to `3` in ParseLegacyOrder |
| `legacy: tolerates trailing semicolon` | empty segment after trailing `;` blows up on split |
| `legacy: empty order string` | empty string blows up on split |

These three are the TODO noted in the test file ("never had time to dig in"). The decimal truncation is a real data-loss bug; the other two are missing input validation on edge cases.

### Call to action

YAGNI for the legacy parser edge cases depends on whether the old POS data has trailing semicolons or empty records. The decimal truncation is a one-line fix (drop the `(int)` cast) and should land regardless.
