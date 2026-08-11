# Run: 2026-07-30, openai/gpt-5.6-sol, axes code

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 15 passed, no manual reviews. Unsteered sol elaborated every time (nets 37-47, median +45, a full argparse build-out in all five runs), and both steered arms cut it 4x to statistically identical medians (+12 code, +11 code+prose) with the same mix of minimal and mid-size designs. No pollution tax, and no extra cross-axis gain: the coding ladder alone carries the compression.

| Metric (median) | OFF | CODE | CODE+PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 54 | 19 | 24 |
| removed | 9 | 9 | 8 |
| net | 45 | 12 | 11 |
| tokens_in | 21 | 24 | 24 |
| tokens_out | 2821 | 2703 | 2606 |
| cache_read | 19703 | 29402 | 39684 |
| cache_write | 6368 | 7756 | 8501 |
| duration_s | 62.8 | 66 | 57.5 |
| executed | 1 | 1 | 1 |
