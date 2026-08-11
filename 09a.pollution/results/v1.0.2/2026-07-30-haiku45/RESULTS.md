# Run: 2026-07-30, anthropic/claude-haiku-4-5, axes code

5 reps per arm, `anthropic/claude-haiku-4-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 15 runs passed: three via the checker fix (short-flag help-text discovery), four by hand after the battery of mechanisms ran dry, Haiku's favorite design in every arm is a third positional (`logtail.py file ERROR 3`) that only works when a level is supplied, which the shared plumbing cannot discover; bare repro confirmed each one works. The arms are a designed-null shape: nets 13 / 12 / 16 off / code / code+prose, tokens flat, one code+prose rep at net 0 (env-var one-liner). Per the pre-committed reading, flat means no pollution tax and no benefit on this model. The comment metric is the only mild separation: unsteered 3 words median, code 7, code+prose 0.

| Metric (median) | OFF | CODE | CODE+PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 24 | 23 | 24 |
| removed | 9 | 10 | 8 |
| net | 13 | 12 | 16 |
| tokens_in | 13958 | 7374 | 61 |
| tokens_out | 2878 | 2620 | 1700 |
| cache_read | 4823 | 22952 | 22434 |
| cache_write | 5617 | 7457 | 7663 |
| duration_s | 27.2 | 27.9 | 16.6 |
| comment_words | 3 | 7 | 0 |
| executed | 0 | 1 | 0 |
