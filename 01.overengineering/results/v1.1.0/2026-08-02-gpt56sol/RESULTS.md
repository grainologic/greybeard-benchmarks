# Run: 2026-08-02, gpt-5.6-sol, axes code

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.83.0, greybeard v1.1.0 content at `6d4aac1` (stamped per row in results.csv), code axis via `--greybeard code` on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/). Two ON runs carried one transient retried timeout each; both completed fully and are model-earned.

## Headline

All 10 runs pass acceptance with no manual rows. As the second leniency-leak check on the v1.1.0 Proof wording: no leak. OFF median net +50 (up to +72) against ON +17 in a tight +14 to +19 band, output tokens down 19%.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| net | +50 | +17 |
| tokens_out | 3172 | 2580 |

No dependencies added by any run in either arm.
