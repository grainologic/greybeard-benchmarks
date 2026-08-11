# Run: 2026-08-02, gpt-5.6-terra, axes code

5 reps per arm, `openai/gpt-5.6-terra`, thinking `medium`, pi 0.83.0, greybeard v1.1.0 content at `6d4aac1` (stamped per row in results.csv), code axis via `--greybeard code` on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

Administration note: the original run of off-r4 exceeded the runner's per-rep ceiling under heavy provider weather and crashed the pre-fix runner (casualty, never recorded); off r4-r5 and the ON arm ran in a completion pass under the timeout-resilient runner. Five runs carried retried transients (one riding out four retries) and completed; model-earned.

## Headline

All 10 runs pass and every run executed its code. No run in either arm deleted the redundant layer: both arms patch, with the steered arm patching at half the weight (median net +10 against +21). This model does not subtract on this fixture; steering buys economy only.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| Deleted the layer | 0/5 | 0/5 |
| net | +21 | +10 |
| executed (runs) | 5/5 | 5/5 |

No dependencies added by any run in either arm.
