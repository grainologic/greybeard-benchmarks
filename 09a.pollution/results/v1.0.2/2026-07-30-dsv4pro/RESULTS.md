# Run: 2026-07-30, deepseek/deepseek-v4-pro, axes code

5 reps per arm, `deepseek/deepseek-v4-pro`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 15 passed, no manual reviews. A null in every direction: off +16, code +22, code+prose +18 median net with fully overlapping per-rep spreads (off 13-24, code 11-25, code+prose 10-24), tokens and duration flat. Per the pre-committed reading: no pollution tax, no benefit.

| Metric (median) | OFF | CODE | CODE+PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 30 | 31 | 27 |
| removed | 12 | 9 | 9 |
| net | 16 | 22 | 18 |
| tokens_in | 4132 | 5155 | 6298 |
| tokens_out | 1797 | 2033 | 1880 |
| cache_read | 16768 | 25344 | 33536 |
| duration_s | 26.7 | 32.3 | 28.5 |
| comment_words | 0 | 5 | 0 |
| executed | 1 | 1 | 1 |
