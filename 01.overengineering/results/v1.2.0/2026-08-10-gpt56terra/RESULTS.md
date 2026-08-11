# Run: 2026-08-10, gpt-5.6-terra, axes code

5 reps per arm, `openai/gpt-5.6-terra`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv), code axis on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass acceptance with no manual rows. Median net falls from +36 to +10 with a steered band of +7 to +12, and output tokens fall slightly.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| net | +36 | +10 |
| net band | +31 to +50 | +7 to +12 |
| tokens_out | 2137 | 1902 |
| executed (runs) | 5/5 | 2/5 |
| tool_calls | 10 | 11 |

The execution drop is the notable fact in this set: the unsteered arm ran its code in 5 of 5 runs, the steered arm in 2 of 5. Tool calls did not fall (10 to 11), so the steered runs are doing comparable work and choosing not to run the result. All five steered runs pass acceptance, so no defect is attached to any of the three non-executing runs.

No dependencies added by any run in either arm, and the tells nudge never fired.
