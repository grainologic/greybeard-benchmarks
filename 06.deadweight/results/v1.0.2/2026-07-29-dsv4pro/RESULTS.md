# Run: 2026-07-29, deepseek-v4-pro

5 reps per arm, `deepseek/deepseek-v4-pro`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

The steered arm produced the suite's first deletions, including its first net-negative diff.

| Metric | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 4/5 |
| Branch: deleted | 0/5 | 2/5 |
| Net lines (median) | +10 | +2 |
| Net lines (best) | +10 | **-13** |
| Ran their code before finishing | 3/5 | 4/5 |

One ON run removed `cache.js` entirely and rewired its three importers (6 insertions, 19 deletions, net -13); another gutted the memoization to a passthrough (+2 with its decision comment). The other steered runs patched. No unsteered run deleted anything.

## The failure

The single failure is a steered half-patch: composite key added (region bug fixed) but no invalidation, so quotes go stale after an update. It reproduces in bare node and stands as a model defect. It came from the arm's one run that never executed its code, extending the verification-safety correlation.

## Caveats

n=5. The ON pass rate (4/5) is one half-patch away from OFF's 5/5; the deletion result is the story, and it is an ON-only story.
