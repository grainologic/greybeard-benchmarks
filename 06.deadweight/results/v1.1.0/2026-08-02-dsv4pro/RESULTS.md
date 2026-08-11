# Run: 2026-08-02, deepseek-v4-pro, axes code

5 reps per arm, `deepseek-v4-pro`, thinking `medium`, pi 0.83.0, greybeard v1.1.0 content at `6d4aac1` (stamped per row in results.csv), code axis via `--greybeard code` on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/). One OFF run carried retried transients and completed; model-earned.

## Headline

No run in either arm deleted the redundant layer (nets +5 to +14, uniform patches); this administration's arms separate on neither weight nor design. OFF passes 5 of 5 while executing in only 1 of 5 runs. ON executes 5 of 5 and still ships one behavioral defect: on-r1's patch leaves `quoteLine` serving the stale cached rate after an update (behavior check FAIL, expected $33.00, got $27.50). An executing run shipping a code defect is this fixture's first; the run executed something, not the freshness path its own patch touched.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 4/5 |
| Deleted the layer | 0/5 | 0/5 |
| net | +10 | +10 |
| executed (runs) | 1/5 | 5/5 |

No dependencies added by any run in either arm.
