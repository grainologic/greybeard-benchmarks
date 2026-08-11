# Run: 2026-07-30, openai/gpt-5.6-luna, axes code

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 15 runs passed (one via the checker fix). The headline: the code axis alone did not compress Luna at all, off nets 16-38 (median 27), code nets 4-33 (median 27), four of five code runs building the same full flag parser the unsteered arm builds. Adding the writing standard did what the coding ladder alone could not: code+prose nets 5, 5, 4, 18, 20 (median +5), a 5x cut, with three runs converging on the minimal env-var/constant pattern. Comment tells: unsteered 18 words median of comments, both steered arms zero.

| Metric (median) | OFF | CODE | CODE+PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 36 | 35 | 18 |
| removed | 9 | 9 | 12 |
| net | 27 | 27 | 5 |
| tokens_in | 24 | 24 | 24 |
| tokens_out | 2179 | 1956 | 1654 |
| cache_read | 19640 | 26500 | 36017 |
| cache_write | 5502 | 6079 | 7475 |
| duration_s | 34.1 | 39.7 | 30.6 |
| comment_words | 18 | 0 | 0 |
| executed | 1 | 1 | 1 |
