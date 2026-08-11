# Run: 2026-08-10, claude-sonnet-5, axes code+prose

5 reps per arm, `claude-sonnet-5`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv). The ON arm carries both axes via `--axes code,prose`, matching the baseline design for this fixture. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass the accuracy gates. Words fall from 257 to 114, and 24 steered tells across the unsteered arm go to zero.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| readme_words | 257 | 114 |
| word band | 246 to 261 | 101 to 140 |
| steered tells (arm total) | 24 | 0 |
| held-out tells (arm total) | 3 | 0 |
| tokens_out | 1147 | 1365 |
| executed (runs) | 1/5 | 5/5 |

Execution is the sharp move in this set: 1 of 5 unsteered runs ran the tool before documenting it, against 5 of 5 steered. Turns rise from 4 to 7 and output tokens rise with them, so the shorter README costs more work, not less.

The unsteered arm is remarkably uniform in length (246 to 261 words) while varying in slop, so the steering is not cutting an outlier, it is cutting the model's settled house style.

The tells nudge never fired, and no run added a dependency.
