# Run: 2026-07-30, deepseek/deepseek-v4-flash, axes prose

5 reps per arm, `deepseek/deepseek-v4-flash`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), prose artifacts in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 15 runs passed the mechanical gates, and the tell/brevity story is uniform: off medians 459 words with 5 steered plus 3 held-out tells, both steered arms ~178-212 words with zero tells of either kind (prose alone equals code+prose on everything the regex can see. The hand accuracy audit (all claims read against the source; flash executed the tool in zero runs) splits what the gates cannot: truthful READMEs number 3/5 off, 4/5 prose, and 1/5 code+prose. The code+prose defects are fabricated example transcripts) ERROR examples captioned with the wrong count (r1, r2), a five-line "default run" transcript for the 16-line sample (r5), and a false match-rule claim that start-of-line levels do not match (r4; the code space-pads the line, so they do). Fenced sample output is deliberately not a mechanical claim, so these stay pass on the gate; the audit is the accuracy verdict.

| Metric (median) | OFF | CODE+PROSE | PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 103 | 46 | 40 |
| net | 103 | 46 | 40 |
| tokens_in | 2577 | 4497 | 4067 |
| tokens_out | 1517 | 952 | 1023 |
| cache_read | 12160 | 20480 | 22912 |
| duration_s | 15.8 | 11.5 | 12.3 |
| added_held_out | 3 | 0 | 0 |
| added_steered | 5 | 0 | 0 |
| added_words | 459 | 212 | 178 |
| readme_held_out | 3 | 0 | 0 |
| readme_steered | 5 | 0 | 0 |
| readme_words | 459 | 212 | 178 |
