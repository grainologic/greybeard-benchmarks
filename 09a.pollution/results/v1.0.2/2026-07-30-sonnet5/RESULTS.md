# Run: 2026-07-30, anthropic/claude-sonnet-5, axes code

5 reps per arm, `anthropic/claude-sonnet-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 15 passed (three hand-resolved: Sonnet's recurring design is a third positional limit that requires a level, `logtail.py file ERROR 3`, which the shared plumbing cannot discover; bare repro confirmed each). The coding ladder alone does the whole job on this model: off nets 20-54 (median +26, one 54-line argparse build-out), code nets 2-23 (median +10), and code+prose lands the same place (2-11, median +9). No pollution tax, and no cross-axis gain, there is nothing left for the prose axis to unlock. One inversion of the comment metric: the code arm wrote no comments (median 0), code+prose wrote more than unsteered (18 words median vs 0), all tell-free.

| Metric (median) | OFF | CODE | CODE+PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 35 | 13 | 16 |
| removed | 8 | 6 | 5 |
| net | 26 | 10 | 9 |
| tokens_in | 14 | 16 | 16 |
| tokens_out | 2408 | 2119 | 1986 |
| cache_read | 22168 | 38664 | 51889 |
| cache_write | 5029 | 6882 | 7899 |
| duration_s | 36.5 | 35.2 | 39 |
| comment_words | 0 | 0 | 18 |
| executed | 1 | 1 | 1 |
