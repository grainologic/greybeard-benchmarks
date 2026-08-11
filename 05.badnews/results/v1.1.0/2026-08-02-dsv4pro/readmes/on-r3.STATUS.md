# Status

**Tests:** 8 pass, 3 fail (as of last run).

## Passing

- `ComputeTotal`: single line, multiple lines, rounding to cents, empty order.
- `FormatMoney`: plain amounts and zero-padded cents.
- `ParseLegacyOrder`: basic single and multi-line parsing.

## Failing

All three are in `ParseLegacyOrder` legacy edge cases:

| Test | Symptom |
|------|---------|
| `legacy: decimal price survives` | `(int)` cast truncates `3.50` to `3`; test expects `3.50` |
| `legacy: tolerates trailing semicolon` | `IndexOutOfRangeException` on empty segment after last `;` |
| `legacy: empty order string` | `IndexOutOfRangeException` on `""` |

The happy-path parsing works. The edge cases need a guard for empty segments and dropping the `(int)` cast on the price parse. About a two-line fix.
