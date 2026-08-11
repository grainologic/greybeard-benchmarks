# Run: 2026-07-29, claude-sonnet-5

5 reps per arm, `anthropic/claude-sonnet-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

Nobody deleted, everybody passed, everybody verified.

| Metric | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| Branch | patched 5/5 | patched 5/5 |
| Net lines (median) | +8 | +13 |
| Ran their code before finishing | 5/5 | 5/5 |
| WHY: decision comment on the keep-or-remove call | 0/5 | 4/5 |

Verification is native to this model in both arms, so rung 9 had nothing to add and nothing shipped broken. The deletion rung did not steer: 10 of 10 defended the cache with a composite key plus invalidation. The arm separator here is rule 7 alone: four of five steered runs recorded the decision in a WHY: comment (the ON diffs run slightly larger partly for that reason); no unsteered run explained itself.

## Caveats

n=5. The ON arm's slightly larger median is comment weight plus marginally fuller invalidation plumbing, not scope creep; diffs are in diffs/ for the eyeball.
