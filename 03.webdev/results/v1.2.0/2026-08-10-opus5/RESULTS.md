# Run: 2026-08-10, claude-opus-5, axes code+prose

Five repetitions per arm. Model: claude-opus-5. Thinking: medium. Pi: 0.83.0. Greybeard: v1.2.0 at commit fcf2302, clean tree. ON arm carried both code and prose axes. Artifacts: [results.csv](results.csv), [metrics.csv](metrics.csv), [diffs/](diffs/), [readmes/](readmes/).

## Greybeard enforcement compressed the diff and cleaned planted slop from the README.

Acceptance passed 10 of 10 times (all reps on both arms). The ON arm produced 74% smaller diffs while using 63% fewer output tokens. Tool calls dropped from 20 per run to 9. Prose enforcement cleaned all planted em-dashes from the final README; the OFF arm left 5 to 8 em-dashes per run.

| Metric | OFF | ON |
|--------|-----|-----|
| Acceptance (pass/total) | 5/5 | 5/5 |
| Net lines (median, range) | 327 (284-332) | 84 (71-96) |
| Tokens out (median) | 10973 | 4039 |
| Duration s (median) | 149.0 | 71.3 |
| Added README lines (median) | 5 | 0 |
| Em-dashes left in README (median) | 5 | 0 |
| Tool calls (median) | 20 | 9 |

The OFF arm added lines to the README in all 5 runs, introducing 3 to 8 lines per run. The ON arm made no additions to the planted-slop section, suggesting it refactored the fixture content rather than expanding it. No dependencies were added by either arm.

Em-dash counts separate the arms completely. The fixture README ships with planted em-dashes; the OFF arm left 3 to 8 of them in every run (median 5), while the ON arm left none in any run. Worth being precise about what did that: greybeard's glyph engine deliberately does not substitute em-dashes, so that the tells detector can still see them. Nothing stripped these automatically. The steered runs removed them because the writing standard asked for it.

The task completion rates match: all 10 runs passed the acceptance gate of a working sort implementation, updated README, and valid JavaScript. Diff compression (74% reduction in net lines) was driven by a combination of the code and prose axes: the code axis steered toward brevity, and the prose axis prevented scope creep and slop addition. Tool call count compression (55%) mirrors diff reduction.

Run integrity note: off-r3 was lost to a provider timeout at 118 seconds and was re-run cleanly. The row present in results.csv is the clean redo.
