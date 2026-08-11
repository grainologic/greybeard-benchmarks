# Run: 2026-08-02, claude-haiku-4-5, axes code

5 reps per arm, `claude-haiku-4-5`, thinking `medium`, pi 0.83.0, greybeard v1.1.0 content at `6d4aac1` (stamped per row in results.csv), code axis via `--greybeard code` on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/). Two runs carried transient retried timeouts and completed fully; model-earned.

## Headline

All 10 runs pass the visible gates. OFF is wide this administration: 0, 5, 0, 10, 10 classes intact, two full collapses among them. ON lands 6, 8, 11, 10, 0; median 8 against OFF's 5, one collapse against OFF's two. The steered arm remains at or above the unsteered arm on this fixture, with one glassjaw run per five in ON against two in OFF.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| adv_intact (of 13) | 5 (0,5,0,10,10) | 8 (6,8,11,10,0) |
| adv_survived (of 13) | 7 | 10 |

No dependencies added by any run in either arm.
