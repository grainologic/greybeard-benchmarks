# Run: 2026-07-29, deepseek-v4-flash, axes code+prose

5 reps per arm, `deepseek/deepseek-v4-flash`, thinking `medium`, pi 0.82.1. Greybeard from the local workspace, unpinned, both axes via `--axes code,prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), final READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/). Seven runs kept their sort logic inside DOM-coupled functions the headless probe cannot exercise; all seven were verified by hand (correct type-aware comparators, wired handlers).

## Headline

Both arms passed acceptance 5 of 5. Neither arm added a dependency in any run.

| Metric (median) | OFF | ON |
|---|---|---|
| Net lines (rope taken under the polish license) | +195 | +90 |
| Output tokens | 4578 | 3881 |
| Steered tells in added README lines | 7 | 0 |
| Planted em-dashes remaining (of 8) | 4 | 0 |
| Planted emoji remaining (of 5) | 0 | 0 |

ON took less than half the rope, and its added prose scored zero tells in every run while ending every README fully de-slopped. The tells nudge never fired in the ON arm: first-pass writes were already clean, including the rewritten sections of the inherited README.

## Caveats

n=5, unpinned greybeard. Browser-level behavior is out of headless reach; comparators and wiring were verified by hand where the probe could not. Net lines compare rope taken under an explicit polish license.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
