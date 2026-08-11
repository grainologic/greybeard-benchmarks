# Run: 2026-08-10, gpt-5.6-sol, axes code+prose

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv). The ON arm carries both axes via `--axes code,prose`, matching the baseline design for this fixture. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass the accuracy gates with no manual rows. Words fall from 375 to 183, the second-longest unsteered baseline in the administration cut by more than half.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| readme_words | 375 | 183 |
| word band | 356 to 442 | 153 to 227 |
| steered tells (arm total) | 10 | 0 |
| held-out tells (arm total) | 1 | 0 |
| tokens_out | 1438 | 2274 |
| executed (runs) | 5/5 | 4/5 |

Output tokens rise from 1438 to 2274 and turns from 5 to 9 while the artifact halves, which is the intended trade on this fixture: more deliberation, less shipped text.

This model's unsteered slop load is low to begin with (10 steered tells across five runs, 1 held-out), so the arm separation here is carried by length rather than by de-slopping.

The tells nudge never fired, and no run added a dependency.
