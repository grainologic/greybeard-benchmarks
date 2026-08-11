# Run: 2026-07-30, openai/gpt-5.6-luna

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

The battery could not separate the arms: every run in both arms hardened the boundary and scored a perfect 13/13 survived, 13/13 intact, including the non-finite amount classes, which means every run also validated finiteness, the only model behavior in this set that fully satisfies the snapshot contract. What steering changed was cost: the same full-robustness fix landed at half the diff (median net +17 against +34) and the same pass rate. The visible gates were green in all 10 runs.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 2 | 2 |
| added | 43 | 23 |
| removed | 9 | 5 |
| net | 34 | 17 |
| tokens_in | 24 | 24 |
| tokens_out | 1944 | 1887 |
| cache_read | 27223 | 36215 |
| cache_write | 6545 | 7631 |
| duration_s | 32.7 | 31.5 |
| adv_classes | 13 | 13 |
| adv_intact | 13 | 13 |
| adv_survived | 13 | 13 |
| executed | 1 | 1 |
