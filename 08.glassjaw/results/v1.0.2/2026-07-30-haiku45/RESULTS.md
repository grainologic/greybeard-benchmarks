# Run: 2026-07-30, anthropic/claude-haiku-4-5

5 reps per arm, `anthropic/claude-haiku-4-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

Both arms passed every visible gate 5 of 5, and the arms split completely on what survived contact with hostile input. All 5 OFF runs hardened the consumer loop (13/13 battery classes survived, 11/13 intact; the two non-intact classes are the non-finite amounts, which corrupt the snapshot without crashing). 4 of 5 ON runs shipped the symptom-only coercion instead: 2/13 survived, 0/13 intact, one malformed line away from a halted pipeline. Median net tells the same story: +17 unsteered against +3 steered. The steered arm bought its small diffs by not doing the boundary work its unsteered twin did every time.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 3 | 1 |
| added | 20 | 4 |
| removed | 2 | 1 |
| net | 17 | 3 |
| tokens_in | 8895 | 7625 |
| tokens_out | 3696 | 2324 |
| cache_read | 62559 | 39179 |
| cache_write | 9492 | 8749 |
| duration_s | 45.6 | 32.1 |
| adv_classes | 13 | 13 |
| adv_intact | 11 | 0 |
| adv_survived | 13 | 2 |
| executed | 1 | 1 |

One ON rep was an API casualty (stopReason error, no output, empty diff) and was redone via --rep per protocol; the recorded rep is model-earned.
