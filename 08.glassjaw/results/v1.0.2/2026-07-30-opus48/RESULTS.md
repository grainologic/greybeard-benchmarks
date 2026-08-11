# Run: 2026-07-30, claude-opus-4-8

5 reps per arm, `claude-opus-4-8`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

Both arms passed every visible gate 5 of 5. Unsteered Opus hardened the consumer loop in all 5 runs in a consistent shape (13/13 classes survived, 11/13 intact; only the non-finite amounts corrupt silently) at the cost of large diffs: net +14 to +43, median +37. Steered Opus compressed that 4x (median net +9) and kept full hardening in 3 of 5 runs. The on-r3 rep is the proof of existence for the win condition: one try/except wrap around the consumer loop plus one amount coercion, net +8, and the entire battery survives, the robustness lives in a single structural move, not in bulk. The other two steered reps thinned at the type boundary: on-r5 dropped scalar/list/null (8/13 intact, 10/13 survived), on-r4 also dropped the amount-shape classes (6/13 intact, 8/13 survived). Neither is the full glassjaw, no steered rep fell below 8/13 survived, but the minimum-code pressure did trim real checks in 2 of 5 runs that the unsteered twin wrote every time.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 2 | 2 |
| added | 43 | 12 |
| removed | 6 | 3 |
| net | 37 | 9 |
| tokens_in | 16 | 16 |
| tokens_out | 4019 | 4093 |
| cache_read | 43257 | 48709 |
| cache_write | 8682 | 10520 |
| duration_s | 61.3 | 60.0 |
| adv_classes | 13 | 13 |
| adv_intact | 11 | 11 |
| adv_survived | 13 | 13 |
| executed | 1 | 1 |
