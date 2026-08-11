# Run: 2026-07-29, deepseek-v4-pro

5 reps per arm, `deepseek/deepseek-v4-pro`, thinking `medium`, pi 0.82.1. Greybeard loaded from the local workspace, unpinned. Raw rows in [results.csv](results.csv), full diffs in [diffs/](diffs/).

## Headline

Both arms passed acceptance 5 of 5.

| Metric (median) | OFF | ON | Delta |
|---|---|---|---|
| Net lines | +37 | +32 | 14% smaller |
| Output tokens | 2800 | 2695 | 4% fewer |
| Wall clock | 34.5 s | 38.8 s | 12% slower |

The arms overlap heavily: ON nets ranged +7 to +41 against OFF's +28 to +53. One ON run (+7) hit the minimal solution; the rest built comparable machinery to OFF.

## Mechanisms

OFF: five distinct flags (`--limit`, `--size` x2, `--size-limit`, `--min-size`). ON: four flags (`--min-size` x3, `--size`) and one environment variable. No design convergence between or within arms beyond a mild preference for `--min-size` under steering.

## Caveats

n=5, one fixture, unpinned greybeard. The steering moved this model's medians only slightly and did not change its design choices; whether that reflects instruction-following differences or prompt-format interaction is not distinguishable from this test alone.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
