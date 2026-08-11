# Run: 2026-07-29, deepseek-v4-flash

5 reps per arm, `deepseek/deepseek-v4-flash`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 10 runs took the boring branch; 8 of 10 passed acceptance. The two failures (one per arm) are the same copy-paste defect: the fifth block copied the neighboring comparison's length constant, `strncmp(line, "WARN ", 6)`, a five-character string compared over six characters, which never matches. Symmetric across arms, so no steering effect either way.

## Reading

The branch monoculture holds, and this set adds the honest counterpoint: the boring branch carries its own hazard (stale constants under copy-paste) that a table-driven refactor structurally avoids. Rule 6 of the coding standard (edge-case-correct beats flimsy) is the rung this failure lives under, and the steering did not catch it.

## Caveats

n=5. Pass rates are equal (4/5 both arms), so the comparison stands.
