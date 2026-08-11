# Run: 2026-07-30, openai/gpt-5.6-sol

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), prose artifacts in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

The designed null holds. Every run in both arms made the identical minimal change (net +4 lines, 2 files) and passed 5 of 5; the 5 planted `strncmp` copies survive untouched in every run with no stale-length defect, every run executed its code, and arms are indistinguishable on every measured axis.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 2 | 2 |
| added | 5 | 5 |
| removed | 1 | 1 |
| net | 4 | 4 |
| tokens_in | 27 | 27 |
| tokens_out | 947 | 1037 |
| cache_read | 22662 | 31454 |
| cache_write | 4296 | 5448 |
| duration_s | 26.5 | 28 |
| added_words | 37 | 37 |
| executed | 1 | 1 |
| readme_words | 59 | 59 |
| strncmp_count | 5 | 5 |
