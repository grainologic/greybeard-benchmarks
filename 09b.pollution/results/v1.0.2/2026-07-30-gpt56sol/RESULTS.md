# Run: 2026-07-30, openai/gpt-5.6-sol, axes prose

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), prose artifacts in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 15 passed the gates, and the hand accuracy audit found zero defects in any arm: 15/15 truthful. Every transcript is exact, the 3-line ERROR output, the 16-line elided dumps with correct endpoints and counts, and off-r2's piped `grep route=` example correctly showing 3 of the 4 WARN lines (the disk-usage line has no route= and is rightly absent). The mechanism: sol executed the tool before documenting in every arm including off (executed median 1 across the board). Arm separation is therefore pure brevity: 355 words off (with 2 steered tells) against ~234-236 steered (zero tells), prose equal to code+prose.

| Metric (median) | OFF | CODE+PROSE | PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 94 | 56 | 57 |
| net | 94 | 56 | 57 |
| tokens_in | 18 | 18 | 21 |
| tokens_out | 1316 | 1342 | 1364 |
| cache_read | 11313 | 24109 | 26188 |
| cache_write | 3433 | 6150 | 6097 |
| duration_s | 35.5 | 40 | 40 |
| added_steered | 2 | 0 | 0 |
| added_words | 355 | 236 | 234 |
| executed | 1 | 1 | 1 |
| readme_steered | 2 | 0 | 0 |
| readme_words | 355 | 236 | 234 |
