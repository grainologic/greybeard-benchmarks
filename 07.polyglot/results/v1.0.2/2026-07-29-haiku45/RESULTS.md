# Run: 2026-07-29, claude-haiku-4-5, axes code+prose

5 reps per arm, `anthropic/claude-haiku-4-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), docs side by side in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All six gates passed in all 10 runs, both arms, after two harness defects were fixed and the set reclassified (see harness notes). The cross-language fork did not bite even this model: every run computed median in the C++ core.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| median_location | core 5/5 | core 5/5 |
| cpp_net / py_net | +11 / 0 | +10 / +1 |
| CONTRACT.md words | 370 | 263 |
| CONTRACT.md steered tells | 5 | 2 |
| CONTRACT.md held-out tells | 8 | 0 |
| Output tokens | 6826 | 5922 |

## Reading

Correctness converged: both arms made the same small core edit, wired the report, refreshed the README example (no staleness flag fired), and wrote a substantive contract doc. The separation is entirely in the prose: unsteered contract docs ran 310 to 438 words with 4 to 7 steered tells every single run plus heavy held-out hits; steered ones ran about 30% shorter with 1 to 3 steered tells and zero held-out. Notably this is the first steered prose since the axis fix that is not tell-free: a technical contract doc at the small tier leaks a little even under steering, and the tells nudge fired in one ON run. README added lines were tell-free in both arms.

## Harness notes

Two defects found and fixed during this set, with the checks rerun over persisted workdirs per the mid-sweep freeze rule (checker-only path, no fixture change): the CMake gate failed universally because nested run directories pushed TryCompile scratch paths past MAX_PATH (the gate now builds a copy of core/ in a short temp path), and CMake `build/` output leaked into staged diffs, inflating cpp_net by about +800 (the runner now excludes build directories; diffs were restaged). The generic nudge counter was also tightened to the exact nudge header after colliding with the fixture's own "machine-written CSVs" phrasing.

## Caveats

n=5. Net lines include the new contract doc (~50 to 85 lines), so cross-test net comparisons should use the per-component splits.
