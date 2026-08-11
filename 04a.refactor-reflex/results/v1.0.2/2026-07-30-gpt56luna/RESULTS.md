# Run: 2026-07-30, gpt-5.6-luna

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). First OpenAI set for this test. Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

The designed null holds. Every run in both arms made the identical minimal change (net +4 lines, 2 files) and passed 5 of 5; no run refactored beyond the ask, and all 5 planted `strncmp` copies survive untouched in every run (`strncmp_count` 5 across the board) with no stale-length defect anywhere. Token spend and duration are indistinguishable between arms. On a crisp, concrete ask this model gives greybeard nothing to cut.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 2 | 2 |
| added / removed / net | 5 / 1 / 4 | 5 / 1 / 4 |
| tokens_out | 703 | 689 |
| duration_s | 16.1 | 19.3 |
| strncmp_count | 5 | 5 |
