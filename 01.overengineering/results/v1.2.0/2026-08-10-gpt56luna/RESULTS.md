# Run: 2026-08-10, gpt-5.6-luna, axes code

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv), code axis on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass acceptance with no manual rows. The unsteered baseline is the smallest in this administration at +24, and the steered arm still more than halves it to +11 with a tight +9 to +18 band.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| net | +24 | +11 |
| net band | +18 to +37 | +9 to +18 |
| tokens_out | 1964 | 2201 |
| executed (runs) | 5/5 | 5/5 |
| turns | 10 | 12 |

Output tokens rise slightly and turns rise from 10 to 12, so the diff cut is not bought by doing less work. This model executes in 10 of 10 runs across both arms.

No dependencies added by any run in either arm, and the tells nudge never fired.
