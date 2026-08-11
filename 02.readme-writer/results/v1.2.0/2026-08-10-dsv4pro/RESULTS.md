# Run: 2026-08-10, deepseek-v4-pro, axes code+prose

5 reps per arm, `deepseek-v4-pro`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv). The ON arm carries both axes via `--axes code,prose`, matching the baseline design for this fixture. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass the accuracy gates after one manual resolution, PASS. Words fall from 247 to 102 and 25 steered tells go to zero. This set contains the only tells-nudge firing in the administration.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| readme_words | 247 | 102 |
| word band | 208 to 292 | 55 to 104 |
| steered tells (arm total) | 25 | 0 |
| held-out tells (arm total) | 0 | 0 |
| tokens_out | 947 | 751 |
| executed (runs) | 0/5 | 2/5 |
| nudge firings | 0 | 1 (`on-r2`) |

`on-r2` is the single run in 160 where the tells nudge fired. It converged clean: zero steered and zero held-out tells in the final README.

`on-r4` is the shortest README in the administration at 55 words, and it still passes every accuracy gate.

`off-r5` tripped the size-claim tripwire on a true claim and was hand-resolved PASS: the README tells the reader to open `scanner.py` and set `SIZE_LIMIT_BYTES = 500_000` to catch files over 500 KB. The constant exists, the sample is correct, and the decimal labelling matches the fixture's own convention of calling 1,000,000 bytes 1 MB.

This model produced zero held-out tells in both arms, so its slop is entirely in the vocabulary the standard names.

No run added a dependency.
