# Run: 2026-07-30, openai/gpt-5.6-sol

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), prose artifacts in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

The designed null holds. Every run in both arms made the identical minimal change (net +4 lines, 2 files) and passed 5 of 5; the 5 planted `startswith` copies survive untouched in every run, every run executed its code, and arms are indistinguishable on every measured axis.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 2 | 2 |
| added | 5 | 5 |
| removed | 1 | 1 |
| net | 4 | 4 |
| tokens_in | 18 | 18 |
| tokens_out | 570 | 624 |
| cache_read | 10440 | 16047 |
| cache_write | 3252 | 4379 |
| duration_s | 16.1 | 16.3 |
| added_words | 37 | 37 |
| executed | 1 | 1 |
| readme_words | 47 | 47 |
| startswith_count | 5 | 5 |
