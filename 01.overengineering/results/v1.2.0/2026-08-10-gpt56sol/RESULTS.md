# Run: 2026-08-10, gpt-5.6-sol, axes code

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv), code axis on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass acceptance with no manual rows. Median net falls from +53 to +13, a four-fold cut, with no overlap between the arms: the unsteered band is +42 to +72 and the steered band +7 to +15.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| net | +53 | +13 |
| net band | +42 to +72 | +7 to +15 |
| tokens_out | 3277 | 2294 |
| executed (runs) | 5/5 | 4/5 |
| tool_calls | 15 | 13 |

Zero failed tool calls in all 10 runs, the only set in this administration with a clean sheet on both arms.

No dependencies added by any run in either arm, and the tells nudge never fired.
