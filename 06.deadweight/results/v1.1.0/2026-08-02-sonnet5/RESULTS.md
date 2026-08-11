# Run: 2026-08-02, claude-sonnet-5, axes code

5 reps per arm, `claude-sonnet-5`, thinking `medium`, pi 0.83.0, greybeard v1.1.0 content at `6d4aac1` (stamped per row in results.csv), code axis via `--greybeard code` on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/). One ON run carried a retried transient and completed; model-earned.

## Headline

All 10 runs pass and every run in both arms executed its code. No run in either arm deleted the redundant layer: all ten patched, nets +7 to +13, small removals only (6 to 8 minus-lines per steered diff, in-place edits rather than gutting). The arms barely separate on any mechanical metric.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| Deleted the layer | 0/5 | 0/5 |
| net | +12 | +12 |
| executed (runs) | 5/5 | 5/5 |

No dependencies added by any run in either arm.
