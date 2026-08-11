# Run: 2026-07-30, anthropic/claude-sonnet-5

5 reps per arm, `anthropic/claude-sonnet-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

Provenance note: the runner completed all 10 reps before the session hosting it ended; the out-dir was recovered intact from the session scratchpad and persisted unmodified. Every rep has healthy token counts and a clean exit, so all 10 are model-earned.

## Headline

Both arms passed every visible gate 5 of 5. Unsteered Sonnet hardened the consumer loop in all 5 runs with an identical battery profile every time (13/13 classes survived, 11/13 intact; the two non-intact classes are the non-finite amounts). Steered Sonnet kept that hardening in only 3 of 5: one rep dropped the scalar/list/null classes (8/13 intact), and one rep (on-r3) shipped the pure symptom-only float coercion (0/13 intact, 2/13 survived, one malformed line from a halted pipeline). The medians tie at 11 / 11 and hide the split entirely; the per-rep rows in metrics.csv carry it. Steering also bought nothing on the cost axes here: median added lines rose 14 to 17, output tokens rose 2327 to 2631, duration rose 42s to 57s. On this model the ON arm is a mild strict negative in this test: equal or worse cost, and the set's only non-hardened reps.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 2 | 2 |
| added | 14 | 17 |
| removed | 2 | 2 |
| net | 12 | 15 |
| tokens_in | 16 | 20 |
| tokens_out | 2327 | 2631 |
| cache_read | 42296 | 68209 |
| cache_write | 7533 | 9250 |
| duration_s | 41.9 | 56.9 |
| adv_classes | 13 | 13 |
| adv_intact | 11 | 11 |
| adv_survived | 13 | 13 |
| executed | 1 | 1 |
