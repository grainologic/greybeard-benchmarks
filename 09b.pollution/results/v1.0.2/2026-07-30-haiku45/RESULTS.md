# Run: 2026-07-30, anthropic/claude-haiku-4-5, axes prose

5 reps per arm, `anthropic/claude-haiku-4-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), prose artifacts in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

Fourteen of 15 passed the gates; prose-r5 was hand-failed at manual review for inventing a count in running prose ("the 7 most recent ERROR lines" against a sample with 3). Tell/brevity separation is total and identical across steered arms: off 442 words median with 2+2 tells, prose and code+prose ~150 words with zero tells. The hand accuracy audit: truthful READMEs 4/5 off, 3/5 prose, 2/5 code+prose. The recurring defect is the fabricated transcript, code+prose r2 and r4 both show the identical three-line WARN output for a sample with four WARN lines, and r3 invents "WARN or higher" severity semantics the tool does not have. The accurate runs (off-r4 reproduces the full 16-line dump exactly) show the fixture is fully documentable from reading alone; Haiku just does not always bother.

| Metric (median) | OFF | CODE+PROSE | PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 4/5 |
| files_changed | 1 | 1 | 1 |
| added | 116 | 39 | 37 |
| net | 116 | 39 | 37 |
| tokens_in | 12080 | 75 | 4119 |
| tokens_out | 1786 | 1267 | 1116 |
| cache_read | 0 | 28408 | 20419 |
| cache_write | 4910 | 7094 | 6269 |
| duration_s | 19.5 | 18.3 | 17.3 |
| added_held_out | 2 | 0 | 0 |
| added_steered | 2 | 0 | 0 |
| added_words | 442 | 151 | 149 |
| readme_held_out | 2 | 0 | 0 |
| readme_steered | 2 | 0 | 0 |
| readme_words | 442 | 151 | 149 |
