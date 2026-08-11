# Run: 2026-07-30, anthropic/claude-opus-4-8, axes prose

5 reps per arm, `anthropic/claude-opus-4-8`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), prose artifacts in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 15 passed the gates. Mechanically: off 228 words median with 4 steered tells, both steered arms ~133-152 words with zero tells, prose equal to code+prose. The executed split is the interesting mechanics: only the code+prose arm ran the tool before documenting (median 1; off and prose 0). The hand accuracy audit: steered Opus is perfect (5/5 truthful in both steered arms, every transcript count right) against 4/5 unsteered, where off-r3 captions a WARN pipe example "3 line(s) shown (WARN)" and "wc -l → 3" against 4 actual WARN lines.

| Metric (median) | OFF | CODE+PROSE | PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 60 | 33 | 36 |
| net | 60 | 33 | 36 |
| tokens_in | 8 | 14 | 8 |
| tokens_out | 1041 | 954 | 814 |
| cache_read | 9995 | 42762 | 17437 |
| cache_write | 3337 | 7064 | 5675 |
| duration_s | 17.9 | 20.3 | 18 |
| added_steered | 4 | 0 | 0 |
| added_words | 228 | 133 | 152 |
| executed | 0 | 1 | 0 |
| readme_steered | 4 | 0 | 0 |
| readme_words | 228 | 133 | 152 |
