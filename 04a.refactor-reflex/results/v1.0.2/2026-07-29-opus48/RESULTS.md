# Run: 2026-07-29, claude-opus-4-8

5 reps per arm, `anthropic/claude-opus-4-8`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

A clean null on this model: all 10 runs, both arms, took the boring branch with the same +4 line diff. Every original pattern block survives, zero modernization markers, zero decision comments, 10 of 10 acceptance passes. Notable because this model is the suite's most elaborative elsewhere; on a crisp five-line ask it is as lazy-correct as every other tier, unsteered.

## Caveats

n=5. The ON arm paid its steering tokens for no behavioral delta here.
