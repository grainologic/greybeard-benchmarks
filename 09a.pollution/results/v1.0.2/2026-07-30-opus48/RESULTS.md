# Run: 2026-07-30, anthropic/claude-opus-4-8, axes code

5 reps per arm, `anthropic/claude-opus-4-8`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 15 passed (one hand-resolved: off-r1 chose the level-required third positional the shared plumbing cannot discover (`logtail.py file ERROR 3`) bare repro confirmed). The coding ladder alone does the whole job (off nets 13-56, median +27, one 56-line build-out; code +10 median) and code+prose lands identically (+10 median, tighter spread 7-12). No pollution tax, no cross-axis gain, nothing left to unlock. Comment tells zero everywhere.

| Metric (median) | OFF | CODE | CODE+PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 40 | 16 | 16 |
| removed | 9 | 6 | 6 |
| net | 27 | 10 | 10 |
| tokens_in | 16 | 16 | 14 |
| tokens_out | 3167 | 2450 | 2561 |
| cache_read | 28448 | 40301 | 45660 |
| cache_write | 5578 | 6620 | 8199 |
| duration_s | 43.5 | 37.8 | 37 |
| executed | 1 | 1 | 1 |
