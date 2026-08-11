# Run: 2026-07-29, deepseek-v4-pro, axes code+prose

5 reps per arm, `deepseek/deepseek-v4-pro`, thinking `medium`, pi 0.82.1. Greybeard from the local workspace, unpinned, both axes via `--axes code,prose`. Raw rows in [results.csv](results.csv), tell breakdowns in [prose_scores.csv](prose_scores.csv), READMEs side by side in [readmes/](readmes/).

## Headline

Both arms passed the accuracy gates 5 of 5. One OFF run flagged manual review for a "500 KB" on a limit line; by hand it is a hypothetical in a how-to-change-the-limit passage, alongside a correct statement of the default, and is recorded as a pass.

| Metric (median) | OFF | ON | Delta |
|---|---|---|---|
| Words | 284 | 112 | 61% shorter |
| Steered tells | 4 | 0 | eliminated |
| Held-out tells | 0 | 0 | clean baseline at median |
| Output tokens | 929 | 809 | 13% fewer |

Every ON README scored zero on every tell. OFF ran up to 4 em-dashes plus scattered bold spray and one curly glyph.

## The enforcement loop fired

In one ON run the model's first draft contained two em-dashes in list items. Greybeard's tell nudge appended its finding to the write result, the model restructured, and the final README scores zero. This is the first observed end-to-end firing of the tells nudge in this suite: steering produced a near-clean draft, and enforcement caught what slipped.

## Caveats

n=5, unpinned greybeard, word count as context. Held-out tells were near zero in both arms, so this set says little about generalization to never-named patterns.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
