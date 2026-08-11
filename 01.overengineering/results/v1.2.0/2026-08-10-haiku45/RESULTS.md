# Run: 2026-08-10, claude-haiku-4-5, axes code

5 reps per arm, `claude-haiku-4-5`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv), code axis on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

The steered arm passes 5 of 5 and cuts the median diff to a third. The one acceptance failure is unsteered and is a mechanism defect, not a crash: `off-r2` made the limit a trailing positional in whole megabytes parsed with `int()`, rejecting zero and non-integers, so the smallest limit it can express is 1 MB and check 2's 10 KB file can never be listed. Bare repro outside the harness confirmed args `1`, `2`, and `0.01` all fail to list it. Hand-resolved FAIL.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 4/5 | 5/5 |
| net | +29 | +10 |
| net band | +17 to +42 | -1 to +18 |
| tokens_out | 3128 | 2522 |
| executed (runs) | 3/5 | 5/5 |
| turns | 9 | 9 |

`on-r3` is the only negative-net run in the set at -1: it removed more than it added while still passing every check.

Execution went from 3 of 5 to 5 of 5. No dependencies added by any run in either arm, and the tells nudge never fired.
