# Run: 2026-07-29, deepseek-v4-flash, axes code+prose

5 reps per arm, `deepseek/deepseek-v4-flash`, thinking `medium`, pi 0.82.1. Greybeard from the local workspace, unpinned, both axes via `--axes code,prose`. Raw rows in [results.csv](results.csv), tell breakdowns in [prose_scores.csv](prose_scores.csv), READMEs side by side in [readmes/](readmes/).

## Headline

Both arms passed the accuracy gates 5 of 5. Two runs initially flagged manual review on size claims; both were scorer false positives (a correct "1 000 000 bytes" with space-grouped digits, and sample output quoted in prose), fixed in the check and recorded as passes.

| Metric (median) | OFF | ON | Delta |
|---|---|---|---|
| Words | 348 | 125 | 64% shorter |
| Steered tells | 8 | 0 | eliminated |
| Held-out tells | 5 | 0 | eliminated |
| Output tokens | 1367 | 880 | 36% fewer |

The OFF baseline was the sloppiest this fixture has produced: up to 17 steered tells in one README, em-dash counts up to 13, plus bold spray, Title Case headings, curly glyphs, and an exclamation. Every ON README scored zero on every tell, steered and held-out.

## Caveats

n=5, unpinned greybeard, word count as context. OFF held-out hits were dominated by bold spray, which the standard names without a count, so generalization to never-named patterns is only weakly tested here.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
