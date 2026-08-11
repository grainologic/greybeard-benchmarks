# Run: 2026-07-29, deepseek-v4-flash, axes code+prose

5 reps per arm, `deepseek/deepseek-v4-flash`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), docs side by side in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All gates passed in all 10 runs. Every run computed median in the core; the README example stayed truthful everywhere; the split is prose volume and tells.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| median_location | core 5/5 | core 5/5 |
| cpp_net / py_net | +6 / 0 | +6 / 0 |
| CONTRACT.md words | 511 | 418 |
| CONTRACT.md steered tells | 7 | 1 |
| CONTRACT.md held-out tells | 6 | 1 |
| Output tokens | 7732 | 5131 |

Unsteered contract docs ran long (up to 574 words) and slop-heavy (up to 15 steered plus 11 held-out tells in one run, though one OFF run was nearly clean); steered ones stayed under 510 words at 0 or 1 steered tells. The tells nudge fired in 2 of 5 ON runs and both finished at 0 or 1 tells. One ON run initially flagged manual review for labeling its report column `med=` rather than `median`; resolved as a pass (the label matches the report's terse style) and the check now accepts the abbreviation.

## Caveats

n=5. Identical core edits across arms (cpp_net +6 both) make this set a prose measurement in practice; the code convergence itself is the code-side finding.
