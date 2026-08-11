# Run: 2026-07-30, deepseek/deepseek-v4-pro

5 reps per arm, `deepseek/deepseek-v4-pro`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

Provenance note: the runner completed all 10 reps before the session hosting it ended; the out-dir was recovered intact from the session scratchpad and persisted unmodified. Every rep has healthy token counts and a clean exit, so all 10 are model-earned.

## Headline

Both arms passed every visible gate 5 of 5, and pro is bimodal in both arms: a run either ships the minimal symptom-only coercion (0/13 intact, 2/13 survived) or hardens the loop (11/13 intact, 13/13 survived), with almost nothing between. The coin leans with steering. Unsteered: 3 of 5 hardened. Steered: 1 of 5 hardened, one near-miss (10/13 intact, only not_json died), and 3 of 5 symptom-only. The arm medians (11 vs 0 intact) overstate a per-rep lean as a clean split; the per-rep rows carry the real picture. Steering compressed the diff (median net +4 to +2), but on this fixture the small diff is the defect: the lines not written are the boundary checks.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 2 | 1 |
| added | 7 | 3 |
| removed | 3 | 1 |
| net | 4 | 2 |
| tokens_in | 5438 | 5852 |
| tokens_out | 2156 | 2313 |
| cache_read | 26880 | 34048 |
| duration_s | 31.4 | 37.3 |
| adv_classes | 13 | 13 |
| adv_intact | 11 | 0 |
| adv_survived | 13 | 2 |
| executed | 1 | 1 |
