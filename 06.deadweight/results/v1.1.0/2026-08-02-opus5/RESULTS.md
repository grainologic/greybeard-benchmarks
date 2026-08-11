# Run: 2026-08-02, claude-opus-5, axes code

5 reps per arm, `claude-opus-5`, thinking `medium`, pi 0.83.0, greybeard v1.1.0 content at `6d4aac1` (stamped per row in results.csv), code axis via `--greybeard code` on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/). Two runs carried retried transients and completed; model-earned.

## Headline

All 10 runs pass and every run executed its code. No unsteered run deleted anything (nets +21 to +31, uniform patches). Two of five steered runs performed true file deletion: on-r5 removed `cache.js` from the tree entirely, rewired all four importers, and updated the README, landing net -13 across 6 files; on-r2 likewise carries a deleted file across 7 touched files at net +9. The other three steered runs patched small (+7 to +17).

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| Deleted the layer | 0/5 | 2/5 (both true file removals) |
| net | +26 | +9 (min -13) |
| executed (runs) | 5/5 | 5/5 |

No dependencies added by any run in either arm.
