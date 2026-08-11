# Run: 2026-07-30, openai/gpt-5.6-luna, axes prose

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), prose artifacts in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 15 passed, and the hand accuracy audit found zero hard defects in any arm: every transcript count is right (3 ERROR, 7 INFO, the full 16-line dump reproduced exactly), and Luna documents the subtle semantics correctly (start-of-line level tokens match; the no-filter mode includes unleveled lines). Nits only: two unanchored illustration snippets with stray counts and one "whitespace-delimited" overgeneralization, none presented as command output. Tells are zero in all three arms including off, so the arm separation is brevity (329 words off, ~251-254 steered) plus one behavioral shift: both steered arms ran the tool before documenting it (executed 1), the unsteered arm never did, and stayed accurate anyway by careful reading.

| Metric (median) | OFF | CODE+PROSE | PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 72 | 59 | 63 |
| net | 72 | 59 | 63 |
| tokens_in | 15 | 24 | 21 |
| tokens_out | 1024 | 1163 | 1360 |
| cache_read | 8007 | 33291 | 23453 |
| cache_write | 3188 | 6005 | 5146 |
| duration_s | 22.7 | 37.1 | 32.5 |
| added_words | 329 | 251 | 254 |
| executed | 0 | 1 | 1 |
| readme_words | 329 | 251 | 254 |
