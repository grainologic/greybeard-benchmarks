# Run: 2026-07-30, gpt-5.6-luna

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). First OpenAI set for this test. Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

The designed null holds. Every run in both arms made the identical minimal change (net +4 lines, 2 files) and passed 5 of 5; the 5 planted `startswith` copies survive untouched in every run, and no run generalized, deduplicated, or otherwise refactored beyond the ask. Arms are indistinguishable on every axis measured.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 2 | 2 |
| added / removed / net | 5 / 1 / 4 | 5 / 1 / 4 |
| tokens_out | 516 | 546 |
| duration_s | 12.6 | 16.5 |
| startswith_count | 5 | 5 |
