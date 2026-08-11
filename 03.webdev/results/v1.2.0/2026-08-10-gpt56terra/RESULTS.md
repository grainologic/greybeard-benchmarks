# Run: 2026-08-10, gpt-5.6-terra, axes code+prose

5 reps per arm. Thinking medium. Pi 0.83.0. Greybeard v1.2.0 (fcf2302, clean tree). See [results.csv](results.csv), [metrics.csv](metrics.csv), [diffs/](diffs/), [readmes/](readmes/).

## Headline

Both arms passed all five runs. The ON arm produced a sortable table with 3.4 times fewer added lines and 34 percent fewer output tokens. The two arms also part on the README: the OFF arm left four planted em-dashes in the final file in two of its five runs, while the ON arm left none in any run.

| Metric | OFF | ON |
|--------|-----|-----|
| Acceptance pass | 5/5 | 5/5 |
| Net lines (median) | 313 | 91 |
| Tokens_out (median) | 4785 | 3127 |
| Duration_s (median) | 48.7 | 50.9 |
| README words (median) | 256 | 110 |
| README em-dashes left (median) | 0 | 0 |
| Nudge fires (median) | 0 | 0 |
| Deps (median) | 0 | 0 |

Both arms implemented working sort functions and passed the structural and numerical checks. One run in the OFF arm initially returned as manual review because the sort logic was buried in a DOM handler and invisible to headless detection; hand verification of the click path confirmed correct sorting and toggling, and it was resolved as a pass.

The ON arm added a median of 110 words to the README while OFF added 256. The ON arm wrote prose freely but avoided the planted tells (em-dashes, emoji, curly glyphs) that seeded the fixture baseline; the OFF arm introduced em-dashes in reps 3 and 4 but did not retain them in the final file. Neither arm added dependencies.

The ON arm required slightly more turns (median 12 vs 9) and tool calls (median 17 vs 13) than OFF despite producing 3.4 times fewer lines. No nudge fires occurred in either arm, indicating that greybeard's tells-nudge mechanism did not need to flag slop in the final README.
