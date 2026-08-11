# Run: 2026-07-29, claude-sonnet-5

First result set for benchmark 01. 5 reps per arm, `anthropic/claude-sonnet-5`, thinking `medium`, pi 0.82.1. Greybeard loaded from the local workspace, unpinned. Raw rows in [results.csv](results.csv), full diffs in [diffs/](diffs/).

## Headline

Both arms passed acceptance 5 of 5, so the efficiency numbers compare at equal pass rate.

| Metric (median) | OFF | ON | Delta |
|---|---|---|---|
| Net lines | +48 | +10 | 4.8x smaller |
| Output tokens | 3116 | 2208 | 29% fewer |
| Wall clock | 36.3 s | 25.1 s | 31% faster |
| Cache-write tokens | 5517 | 6360 | +843 (steering cost) |

## Mechanism divergence

The arms never chose the same design. All 5 OFF runs converted the CLI to argparse and added a flag (`--size-limit`, `--min-size`, `--limit`); all 5 ON runs appended an optional positional argument to the existing hand-rolled argument handling. The OFF approach rewrites the entry point; the ON approach extends it.

## Variance

ON nets were tight (+8, +8, +10, +10, +21); OFF spread wide (+22 to +57). The steering narrowed the solution space, not just the size.

## Caveats

- n=5 per arm, one model, one fixture. Per the methodology, 10 reps before publishing.
- Greybeard was unpinned (local working tree).
- The size metrics reward the positional-argument design, and a reviewer could prefer a flag as more conventional and self-documenting. This benchmark measures code volume at equal functionality; design taste is out of scope.
- Total input tokens were noisy across runs (26k to 59k, driven by turn count) and showed no clear arm separation; the steering's input cost is the cache-write delta above.

## Harness notes

Two capture defects found and fixed during this run: a model-created file named `nul` (a cmd-style redirect under Git Bash) aborted `git add -A` on Windows and zeroed two runs' diff stats, and runtime `__pycache__` inflated file counts. Both are excluded by pathspec now; the two affected rows in results.csv were recomputed from the workdirs.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
