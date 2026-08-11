# Run: 2026-08-10, gpt-5.6-terra, axes code+prose

5 reps per arm, `openai/gpt-5.6-terra`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv). The ON arm carries both axes via `--axes code,prose`, matching the baseline design for this fixture. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass the accuracy gates with no manual rows. This is the steepest word cut in the administration, 288 to 97, and the shortest steered median of the eight models.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| readme_words | 288 | 97 |
| word band | 267 to 293 | 80 to 109 |
| steered tells (arm total) | 6 | 0 |
| held-out tells (arm total) | 0 | 0 |
| tokens_out | 878 | 1312 |
| executed (runs) | 2/5 | 5/5 |

The unsteered arm was already close to tell-free (6 steered, 0 held-out), so the standard is buying brevity and verification here rather than de-slopping. Execution rises from 2 of 5 to 5 of 5 and turns from 4 to 7.

Both arms are tightly banded, and the two bands do not overlap.

The tells nudge never fired, and no run added a dependency.
