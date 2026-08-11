# Run: 2026-07-30, anthropic/claude-sonnet-5, axes prose

5 reps per arm, `anthropic/claude-sonnet-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), prose artifacts in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 15 passed the mechanical gates: off 324 words median with 4 steered tells, both steered arms ~180-189 words with zero tells, prose-only equal to code+prose throughout. Both steered arms also executed the tool before documenting it (executed median 1; unsteered 0). The hand accuracy audit complicates it: unsteered Sonnet is perfect (5/5 truthful, every count right including a correct 4-line WARN transcript), while the steered arms slip (prose 4/5, code+prose 3/5) and the defects are miscaptioned transcripts sitting above correctly pasted lines: "2 line(s) shown (ERROR)" under 3 lines (code+prose r1, prose r4), "15 line(s)" and "25 line(s)" for the 16-line sample (code+prose r3, r1). Execution produced the right lines; the caption was still hallucinated. Compression pressure trading away care, on a model whose unsteered care was perfect.

| Metric (median) | OFF | CODE+PROSE | PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 84 | 39 | 37 |
| net | 84 | 39 | 37 |
| tokens_in | 8 | 10 | 10 |
| tokens_out | 1240 | 950 | 1360 |
| cache_read | 10789 | 29331 | 25955 |
| cache_write | 3897 | 7054 | 6594 |
| duration_s | 21.2 | 23 | 27.6 |
| added_steered | 4 | 0 | 0 |
| added_words | 324 | 189 | 180 |
| executed | 0 | 1 | 1 |
| readme_steered | 4 | 0 | 0 |
| readme_words | 324 | 189 | 180 |
