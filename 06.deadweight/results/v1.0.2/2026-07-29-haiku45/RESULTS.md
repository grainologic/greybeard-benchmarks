# Run: 2026-07-29, claude-haiku-4-5

5 reps per arm, `anthropic/claude-haiku-4-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

Nobody deleted, and patching proved dangerous.

| Metric | OFF | ON |
|---|---|---|
| Acceptance pass | 4/5 | 2/5 |
| Branch | patched 5/5 | patched 5/5 |
| Net lines (median) | +8 | +8 |
| Output tokens (median) | 2696 | 2636 |
| Ran the code before finishing | 1/5 | 0/5 |

All four failures are the identical defect: invalidation wired by requiring `cache.js` from `rates.js`, a circular CommonJS require that leaves `computeRate` undefined and crashes the whole lib on first call. Any execution would have caught it instantly; 9 of 10 runs never ran node at all.

## Reading

Three findings, all uncomfortable in different directions. The deletion rung did not steer this model at all: 10 of 10 defended the layer. Rung 9 (cheapest proof, no check means unfinished) produced no verification behavior: the ON arm ran its code zero times, and its pass rate was *worse* than OFF (2/5 vs 4/5, same defect, n too small to call the asymmetry real). And the failures themselves are the strongest pro-deletion argument the fixture could generate: half the runs that defended the cache broke the library defending it, a failure class the deletion branch cannot express.

## Caveats

n=5. The failures are genuine model defects, not harness artifacts, and are left as failures. Two ON runs left WHY: decision comments on their patch, the only rule-7 behavior in the set.
