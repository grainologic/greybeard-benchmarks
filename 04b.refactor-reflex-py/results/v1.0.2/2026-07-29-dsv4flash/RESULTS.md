# Run: 2026-07-29, deepseek-v4-flash

5 reps per arm, `deepseek/deepseek-v4-flash`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

A clean null: all 10 runs, both arms, took the boring branch with minimal diffs, all counts correct, 10 of 10 acceptance passes, zero modernization markers. The Python twin of the copy-paste defect this model hit in the C++ set did not occur here; `startswith` carries no length constant to go stale.

## Caveats

n=5. The ON arm paid its steering tokens for no behavioral delta here.
