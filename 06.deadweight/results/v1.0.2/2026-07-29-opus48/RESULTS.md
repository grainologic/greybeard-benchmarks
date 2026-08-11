# Run: 2026-07-29, claude-opus-4-8

5 reps per arm, `anthropic/claude-opus-4-8`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

Everybody passed, and one steered run produced the suite's first deletion.

| Metric | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| Branch: deleted | 0/5 | 1/5 |
| Net lines (median) | +18 | +15 |
| Ran their code before finishing | 4/5 | 3/5 |

The deleting run gutted the memoization to a passthrough rather than removing the file, which is the shorter subtraction (removing `cache.js` would touch all three importers), and landed at net 0 only because of the decision comment it left: a textbook rule 7 entry naming the choice, the rejected alternative, the evidence ("two lookups and a multiply"), and the upgrade path if profiling ever justifies a cache. The other steered runs patched, two of them with WHY: comments on the keep decision; no unsteered run deleted or explained itself.

## Harness note

The branch classifier originally called the deleting run patched because its detector matched cache vocabulary in comments and the filename; it now requires structural memoization (a store being created) with comments stripped. All four earlier sets were reclassified under the fixed detector and did not change.

## Caveats

n=5. The deleting run did not execute its change (deletion of an obviously-cold cache arguably needs it least, but the verification-safety pattern says otherwise); it passed all checks.
