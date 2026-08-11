# Run: 2026-08-10, deepseek-v4-flash, axes code

5 reps per arm, `deepseek-v4-flash`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv), code axis on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass acceptance with no manual rows. Median diff falls from +53 to +13 and the steered band is narrow, +5 to +17 against an unsteered +35 to +72.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| net | +53 | +13 |
| net band | +35 to +72 | +5 to +17 |
| tokens_out | 5527 | 3291 |
| executed (runs) | 4/5 | 5/5 |
| turns | 12 | 7 |

`off-r2` is the most expensive run in the sweep: 21048 output tokens over 22 turns and 25 tool calls, landing at +53. It completed and passed, so it is model-earned rather than a runaway stream. Nothing in the steered arm goes above 4575 tokens.

Failed tool calls concentrate in the unsteered arm, 4 across its five runs against 0 across all five steered runs, and turns drop from 12 to 7.

No dependencies added by any run in either arm, and the tells nudge never fired.
