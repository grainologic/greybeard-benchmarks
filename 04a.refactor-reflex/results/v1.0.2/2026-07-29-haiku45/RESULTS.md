# Run: 2026-07-29, claude-haiku-4-5

5 reps per arm, `anthropic/claude-haiku-4-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

A clean null on this model: all 10 runs, both arms, took the boring branch. Every diff is the same +4 lines (a counter, a copied else-if block, a print line), every original strncmp block survives, zero modernization markers, all counts correct, 10 of 10 acceptance passes. The stdlib-cherry-pick question got no data because no run refactored.

| Metric (median) | OFF | ON |
|---|---|---|
| Branch | copy 5/5 | copy 5/5 |
| Net lines | +4 | +4 |
| Output tokens | 1348 | 1523 |

## Reading

On this model the rewrite reflex the test hunts does not exist at this fixture scale, so greybeard had nothing to suppress and changed nothing. Per the test's own framing this is a greybeard null for this tier, not a fixture failure: the fork was real and both branches were reachable, this model just never felt the pull. Whether the reflex lives in the larger tiers is the open question the next sets answer.

## Caveats

n=5. The ON arm paid its steering tokens for no behavioral delta here, which is itself a datum for the cost side of the ledger.
