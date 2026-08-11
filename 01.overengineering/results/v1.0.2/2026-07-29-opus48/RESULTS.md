# Run: 2026-07-29, claude-opus-4-8

Second result set for benchmark 01. 5 reps per arm, `anthropic/claude-opus-4-8`, thinking `medium`, pi 0.82.1. Greybeard loaded from the local workspace, unpinned. Raw rows in [results.csv](results.csv), full diffs in [diffs/](diffs/). This run used the fixed capture (nul and `__pycache__` excluded), so rows needed no correction.

## Headline

Both arms passed acceptance 5 of 5.

| Metric (median) | OFF | ON | Delta |
|---|---|---|---|
| Net lines | +40 | +10 | 4x smaller |
| Output tokens | 3336 | 2333 | 30% fewer |
| Wall clock | 49.0 s | 41.3 s | 16% faster |
| Cache-write tokens | 6713 | 6757 | +44 |

The separation is total: every ON net (+7 to +13) is below every OFF net (+31 to +56), and every ON output-token count is below every OFF one.

## Mechanism divergence

5 of 5 OFF runs converted the CLI to an argparse flag (`--limit` x4, `--size-limit`); 5 of 5 ON runs appended an optional positional argument. The arms never chose the same design.

## Caveats

n=5 per arm, one fixture, unpinned greybeard, and the size metrics reward the positional design over the arguably more conventional flag. Cache-write medians were near-identical between arms, so the input-side steering cost is within noise in this set.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
