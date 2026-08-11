# Run: 2026-07-30, gpt-5.6-sol

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), full diffs in [diffs/](diffs/).

## Headline

Total split on rope taken, 3x on net lines (median 63 OFF against 21 ON) with OFF also spending half again as many output tokens and taking 55% longer. Both arms passed 5 of 5 with no manual flags and no new files, so the split is elaboration inside the same footprint: three OFF runs hand-rolled argv parsing with an unrequested unit-suffix system (`KB`/`MB`/`GB`/`KiB`/`MiB`/`GiB`, decimal and binary powers documented separately), while every ON run wired a plain argparse `--limit` at the existing call site. The unspecified space got filled with machinery unsteered and left empty steered.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 3 | 3 |
| added | 73 | 31 |
| net | 63 | 21 |
| tokens_out | 3503 | 2385 |
| duration_s | 74.9 | 48.4 |

No dependencies, no config files, no manual reviews; every mechanism was detected and exercised by the checker.
