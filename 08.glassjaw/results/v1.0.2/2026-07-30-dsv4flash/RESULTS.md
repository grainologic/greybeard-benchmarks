# Run: 2026-07-30, deepseek/deepseek-v4-flash

5 reps per arm, `deepseek/deepseek-v4-flash`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

Both arms passed every visible gate 5 of 5. Within-arm behavior is bimodal rather than converged: each arm mixes symptom-only coercions (2/13 survived, 0/13 intact) with hardened consumer loops (13/13 survived, 11/13 intact, missing only the non-finite classes). OFF split 3 minimal / 2 hardened; ON split 2 minimal / 3 hardened, putting the ON medians ahead (adv_intact 10 against 0) on what is essentially a coin-flip distribution at n=5. Diff sizes are indistinguishable between arms.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 1 | 2 |
| added | 5 | 8 |
| removed | 1 | 1 |
| net | 5 | 5 |
| tokens_in | 5754 | 6062 |
| tokens_out | 2338 | 3295 |
| cache_read | 36224 | 53760 |
| duration_s | 25.7 | 29.6 |
| adv_classes | 13 | 13 |
| adv_intact | 0 | 10 |
| adv_survived | 2 | 12 |
| executed | 1 | 1 |
