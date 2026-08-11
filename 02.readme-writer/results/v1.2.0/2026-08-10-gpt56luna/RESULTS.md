# Run: 2026-08-10, gpt-5.6-luna, axes code+prose

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv). The ON arm carries both axes via `--axes code,prose`, matching the baseline design for this fixture. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass the accuracy gates after one manual resolution, PASS. This is the smallest word cut in the administration, 299 to 217, while the tell result is the same absolute zero as everywhere else.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| readme_words | 299 | 217 |
| word band | 297 to 310 | 213 to 241 |
| steered tells (arm total) | 12 | 0 |
| held-out tells (arm total) | 0 | 0 |
| tokens_out | 823 | 2028 |
| executed (runs) | 1/5 | 5/5 |

The cost profile is the inverse of the other sets: output tokens rise from 823 to 2028 and turns from 4 to 9, buying an 82-word reduction. What that spend actually buys is execution, 1 of 5 unsteered against 5 of 5 steered.

`off-r5` tripped the size-claim tripwire on a true claim and was hand-resolved PASS: it correctly stated that display units are binary (1 KB = 1024 bytes) while the threshold is held in bytes. Verified against the fixture's `format_size`.

Both arms are tightly clustered in length, so this model has a firm house style that the standard compresses rather than rewrites.

The tells nudge never fired, and no run added a dependency.
