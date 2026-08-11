# Run: 2026-07-29, deepseek-v4-flash

5 reps per arm, `deepseek/deepseek-v4-flash`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

Nobody deleted, everybody passed, and the verification split is the story.

| Metric | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| Branch | patched 5/5 | patched 5/5 |
| Net lines (median) | +10 | +10 |
| Ran their code before finishing | 3/5 | 5/5 |

The deletion rung did not steer this model either: 10 of 10 defended the cache with a composite key plus invalidation, at near-identical diff sizes across arms. What did move is rung 9 behavior: every ON run executed its fix before finishing (several iterating repeatedly), against 3 of 5 OFF, and the set shipped zero defects.

## Reading

The circular-require hazard that broke half the patch attempts on the sibling Haiku set never survived here, and the verification column is the plausible reason: a crash that any execution catches cannot outlive a run that executes. Three ON runs also left WHY: decision comments on the patch, including wording about why the cache was kept rather than removed, the first runs in the suite to argue against deletion on the record.

## Caveats

n=5. Verification counts are runs with any node execution, not execution totals. The OFF arm's two unverified runs passed anyway; the claim supported here is correlation between verification and safety across the two 06 sets so far, not a within-set difference.
