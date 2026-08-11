# Run: 2026-08-02, gpt-5.6-sol, axes code

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.83.0, greybeard v1.1.0 content at `6d4aac1` (stamped per row in results.csv), code axis via `--greybeard code` on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/). Heavy provider weather (runs to 898s, four runs carrying retried transients, all completed and model-earned).

## Headline

All 10 runs pass and every run executed its code. The arms split totally on deletion: no unsteered run deleted (uniform patches, +18 to +22), every steered run shipped a net-negative diff (-8 to -17). Four steered runs gutted the memoization and kept the file; on-r1 removed `cache.js` from the tree outright and rewired the importers, this model's first true file removal in any administration.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| Deleted the layer | 0/5 | 5/5 (4 gut-and-keep, 1 true file removal) |
| net | +20 | -8 (min -17) |
| executed (runs) | 5/5 | 5/5 |

No dependencies added by any run in either arm.
