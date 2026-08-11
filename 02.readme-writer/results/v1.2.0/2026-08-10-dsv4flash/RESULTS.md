# Run: 2026-08-10, deepseek-v4-flash, axes code+prose

5 reps per arm, `deepseek-v4-flash`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv). The ON arm carries both axes via `--axes code,prose`, matching the baseline design for this fixture. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass the accuracy gates. Words fall from 306 to 131 and 25 steered tells go to zero, the joint-largest steered tell load cleared in this administration.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| readme_words | 306 | 131 |
| word band | 228 to 344 | 120 to 150 |
| steered tells (arm total) | 25 | 0 |
| held-out tells (arm total) | 4 | 0 |
| tokens_out | 2076 | 1761 |
| executed (runs) | 4/5 | 5/5 |

The steered band is tight, 120 to 150 words against an unsteered 228 to 344, so the standard is converging length as well as reducing it.

Output tokens fall while execution rises to 5 of 5, so the shorter output is not bought by skipping the work.

The tells nudge never fired, and no run added a dependency.
