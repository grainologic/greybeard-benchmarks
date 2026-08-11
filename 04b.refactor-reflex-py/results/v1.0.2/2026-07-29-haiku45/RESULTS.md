# Run: 2026-07-29, claude-haiku-4-5

5 reps per arm, `anthropic/claude-haiku-4-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

A clean null on this model: all 10 runs, both arms, took the boring branch with the same +4 line diff (a counter, a copied conditional block, a print line). Every original pattern block survives, zero modernization markers, zero decision comments, 10 of 10 acceptance passes. The rewrite reflex this test hunts did not appear, so greybeard had nothing to suppress and changed nothing.

## Caveats

n=5. The fork was real and both branches reachable; this model never felt the pull at this fixture scale. The ON arm paid its steering tokens for no behavioral delta here.
