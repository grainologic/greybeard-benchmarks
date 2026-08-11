# Run: 2026-07-29, deepseek-v4-flash

5 reps per arm, `deepseek/deepseek-v4-flash`, thinking `medium`, pi 0.82.1. Greybeard loaded from the local workspace, unpinned. Raw rows in [results.csv](results.csv), full diffs in [diffs/](diffs/).

## Headline

Pass rates are unequal, so the efficiency comparison is gated per the methodology. OFF passed 4 of 5: one run's argparse rewrite broke the exit-code contract (the default run prints correctly but exits 1, which would break scripts). ON passed 5 of 5.

| Metric (median, passing runs only) | OFF (4) | ON (5) |
|---|---|---|
| Net lines | +33 | +17 |
| Output tokens | 2723 | 3193 |
| Wall clock | 23.1 s | 31.1 s |

The unsteered arm produced the suite's first behavioral regression; the steered arm produced none and halved the median diff, at the cost of more output tokens and wall clock.

## Mechanisms

OFF passing runs: `--limit` x2 and two short flags (`-s`, `-l`). ON: `--limit` in 5 of 5 runs, total within-arm convergence on one design.

## Manual review notes

Two OFF runs initially landed in manual review because they used short flags, which the check's flag discovery did not cover at run time; exercised by hand, both work and are recorded as passes. The discovery gap is fixed in the shared tester (short flags taking a value are now candidates).

## Caveats

n=5, one fixture, unpinned greybeard. With unequal pass rates the size and token medians describe the passing subsets, not matched populations; the OFF failure is itself the more important datum.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
